import json
import os
import sys

from arxiv_assistant.apis.arxiv import get_papers_from_arxiv
from arxiv_assistant.apis.semantic_scholar import get_authors
from arxiv_assistant.environment import AUTHOR_ID_SET, SYSTEM_PROMPT, CONFIG, NOW_DAY, NOW_MONTH, NOW_YEAR, OUTPUT_DEBUG_FILE_FORMAT, OUTPUT_JSON_FILE_FORMAT, OUTPUT_MD_FILE_FORMAT, POSTFIX_PROMPT_ABSTRACT, POSTFIX_PROMPT_TITLE, S2_API_KEY, SCORE_PROMPT, SLACK_KEY, TOPIC_PROMPT
from arxiv_assistant.filters.filter_author import filter_papers_by_hindex, select_by_author
from arxiv_assistant.filters.filter_gpt import filter_by_gpt
from arxiv_assistant.paper_topics import build_daily_topic_bundle, build_hotspot_paper_bundle, ensure_topic_fields_for_mapping, sort_paper_mapping_for_daily_display
from arxiv_assistant.push_to_slack import push_to_slack
from arxiv_assistant.renderers.paper.render_daily import render_daily_md, render_summary_table
from arxiv_assistant.utils.io import copy_file_or_dir, delete_file_or_dir
from arxiv_assistant.utils.llm_gateway import BACKEND_OPENAI, LEDGER, describe_backend, public_model_label, resolve_backend
from arxiv_assistant.utils.pipeline_health import assess_paper_filter_health, format_banner
from arxiv_assistant.utils.utils import EnhancedJSONEncoder

if __name__ == "__main__":
    # get the paper list from arxiv
    all_entries, arxiv_paper_dict = get_papers_from_arxiv(CONFIG, source="rss")
    paper_list = list(set(v for area_papers in arxiv_paper_dict.values() for v in area_papers))
    print("Total number of papers:" + str(len(paper_list)))
    if len(paper_list) == 0:
        print("No papers found")
        exit(0)

    # get the author list from papers
    if CONFIG["SELECTION"].getboolean("run_author_match"):
        all_authors = set()
        for paper in paper_list:
            all_authors.update(set(paper.authors))
        print("Getting author info for " + str(len(all_authors)) + " authors")
        all_authors = get_authors(list(all_authors), S2_API_KEY, config=CONFIG)
    else:
        print("Skipping author info")
        all_authors = {}

    # dump all papers for debugging
    if CONFIG["OUTPUT"].getboolean("dump_debug_file"):
        with open(OUTPUT_DEBUG_FILE_FORMAT.format("config.json"), "w") as outfile:
            json.dump({section: dict(CONFIG[section]) for section in CONFIG.sections()}, outfile, cls=EnhancedJSONEncoder, indent=4)
        with open(OUTPUT_DEBUG_FILE_FORMAT.format("author_id_set.json"), "w") as outfile:
            json.dump(list(AUTHOR_ID_SET), outfile, cls=EnhancedJSONEncoder, indent=4)
        with open(OUTPUT_DEBUG_FILE_FORMAT.format("all_papers.json"), "w") as outfile:
            json.dump(paper_list, outfile, cls=EnhancedJSONEncoder, indent=4)
        with open(OUTPUT_DEBUG_FILE_FORMAT.format("all_authors.json"), "w") as outfile:
            json.dump(all_authors, outfile, cls=EnhancedJSONEncoder, indent=4)

    # initialize vars for filtering
    selected_paper_dict = {}
    filtered_paper_dict = {}  # NOTE: NOT USED HERE

    # select papers by author
    if CONFIG["SELECTION"].getboolean("run_author_match"):
        paper_list, selected_results = select_by_author(
            all_authors,
            paper_list,
            AUTHOR_ID_SET,
            CONFIG
        )
        selected_paper_dict.update(selected_results)
    else:
        print("Skipping selection by author")

    # filter papers by h-index
    if CONFIG["SELECTION"].getboolean("run_author_match"):
        paper_list, filtered_results = filter_papers_by_hindex(
            all_authors,
            paper_list,
            CONFIG
        )
        filtered_paper_dict.update(filtered_results)
    else:
        print("Skipping h-index filtering")

    hotspot_paper_bundle = build_hotspot_paper_bundle((NOW_YEAR, NOW_MONTH, NOW_DAY), {})

    # filter papers by GPT
    if CONFIG["SELECTION"].getboolean("run_openai"):
        paper_filter_mode = CONFIG["PAPER_FILTER"]["mode"].strip().lower() if CONFIG.has_section("PAPER_FILTER") else "api_only"

        if paper_filter_mode == "api_only":
            # Historical path, unchanged: single-call GPT scoring over the batch.
            selected_results, filtered_results, total_prompt_cost, total_completion_cost, total_prompt_tokens, total_completion_tokens = filter_by_gpt(
                paper_list,
                SYSTEM_PROMPT,
                TOPIC_PROMPT,
                SCORE_PROMPT,
                POSTFIX_PROMPT_TITLE,
                POSTFIX_PROMPT_ABSTRACT,
                CONFIG,
            )
        else:
            from arxiv_assistant.filters.paper_filter import ApiScoreFilter, AgentFilter, cascade_filter
            from arxiv_assistant.apis.claude_agent import judge_paper_with_agent  # subagent transport (added in this stage)

            api_filter = ApiScoreFilter(
                prompts=(SYSTEM_PROMPT, TOPIC_PROMPT, SCORE_PROMPT, POSTFIX_PROMPT_TITLE, POSTFIX_PROMPT_ABSTRACT),
                config=CONFIG,
            )
            agent_filter = AgentFilter(config=CONFIG, agent_fn=judge_paper_with_agent)
            verdicts = cascade_filter(
                paper_list, TOPIC_PROMPT, CONFIG,
                rule_filter=None,          # h-index pre-filter already ran above (main.py:62-71)
                api_filter=api_filter,
                agent_filter=agent_filter,
            )
            # Project verdicts back into the historical selected/filtered mappings so all
            # downstream rendering/archival/bilingual code is untouched.
            import dataclasses as _dc
            from arxiv_assistant.paper_topics import ensure_topic_fields as _ensure
            id_to_paper = {p.arxiv_id: p for p in paper_list}
            selected_results, filtered_results = {}, {}
            for paper, v in zip(paper_list, verdicts):
                entry = _ensure({
                    "ARXIVID": paper.arxiv_id,
                    "COMMENT": v.rationale,
                    "RELEVANCE": int(round(v.relevance)),
                    "NOVELTY": int(round(v.novelty)),
                    "SCORE": int(round(v.relevance)) + int(round(v.novelty)),
                    "FILTER_EVIDENCE": v.evidence,
                    **_dc.asdict(id_to_paper[paper.arxiv_id]),
                }, arxiv_id=paper.arxiv_id)
                if v.keep:
                    selected_results[paper.arxiv_id] = entry
                else:
                    filtered_results[paper.arxiv_id] = entry
            # Costs: agent runs on the subscription quota (not per-call billed), so report API costs only.
            total_prompt_cost, total_completion_cost, total_prompt_tokens, total_completion_tokens = api_filter.last_costs[0], api_filter.last_costs[1], api_filter.last_costs[2], api_filter.last_costs[3]

        selected_paper_dict.update(selected_results)
        filtered_paper_dict.update(filtered_results)

        scored_results_for_hotspot = ensure_topic_fields_for_mapping(
            {
                arxiv_id: paper_entry
                for arxiv_id, paper_entry in {**selected_results, **filtered_results}.items()
                if "RELEVANCE" in paper_entry or "NOVELTY" in paper_entry
            }
        )
        hotspot_paper_bundle = build_hotspot_paper_bundle(
            (NOW_YEAR, NOW_MONTH, NOW_DAY),
            # With hotspots off there is no page to divert papers to, so they stay in the daily list.
            scored_results_for_hotspot if CONFIG["HOTSPOTS"].getboolean("enabled", fallback=False) else {},
            max_daily_hot=CONFIG["HOTSPOTS"].getint("paper_spotlight_max_daily_hot", fallback=6),
            max_new_frontier=CONFIG["HOTSPOTS"].getint("paper_spotlight_max_new_frontier", fallback=4),
            daily_hot_score_cutoff=CONFIG["HOTSPOTS"].getint("paper_spotlight_daily_hot_score_cutoff", fallback=15),
            daily_hot_relevance_cutoff=CONFIG["HOTSPOTS"].getint("paper_spotlight_daily_hot_relevance_cutoff", fallback=7),
            new_frontier_score_cutoff=CONFIG["HOTSPOTS"].getint("paper_spotlight_new_frontier_score_cutoff", fallback=15),
            new_frontier_novelty_cutoff=CONFIG["HOTSPOTS"].getint("paper_spotlight_new_frontier_novelty_cutoff", fallback=8),
        )
        hotspot_paper_ids = set(hotspot_paper_bundle["papers"].keys())
        if hotspot_paper_ids:
            selected_paper_dict = {
                arxiv_id: paper_entry
                for arxiv_id, paper_entry in selected_paper_dict.items()
                if arxiv_id not in hotspot_paper_ids
            }
            for arxiv_id in hotspot_paper_ids:
                spotlight_entry = dict(scored_results_for_hotspot[arxiv_id])
                spotlight_entry["DIVERTED_TO_HOTSPOT_PAPERS"] = True
                spotlight_entry["FILTER_REASON"] = "Diverted to the daily hotspot paper spotlight."
                filtered_paper_dict[arxiv_id] = {
                    **filtered_paper_dict.get(arxiv_id, {}),
                    **spotlight_entry,
                }
    else:
        total_prompt_cost, total_completion_cost, total_prompt_tokens, total_completion_tokens = 0.0, 0.0, 0, 0
        print("Skipping GPT filtering")

    selected_paper_dict = sort_paper_mapping_for_daily_display(selected_paper_dict)
    filtered_paper_dict = ensure_topic_fields_for_mapping(filtered_paper_dict)

    # An empty archive must never be indistinguishable from a working one. If the
    # filter was supposed to call a model and burned zero tokens, say so here and
    # stamp it into the bundle so the weekly digest and any CI check can see it.
    total_scanned_papers = sum(len(area_papers) for area_papers in arxiv_paper_dict.values())
    filter_health = assess_paper_filter_health(
        scanned_papers=total_scanned_papers,
        selected_papers=len(selected_paper_dict),
        prompt_tokens=total_prompt_tokens,
        completion_tokens=total_completion_tokens,
        llm_filtering_enabled=(
            CONFIG["SELECTION"].getboolean("run_openai")
            and (
                CONFIG["SELECTION"].getboolean("run_title_filter")
                or CONFIG["SELECTION"].getboolean("run_abstract_filter")
            )
        ),
        # The authoritative signal. Token counts mean nothing on the llmcall
        # chain, which reports none; "we tried N calls and M worked" is the
        # statement that holds on every backend.
        llm_calls_attempted=LEDGER.attempted,
        llm_calls_succeeded=LEDGER.succeeded,
    )
    if filter_health.is_outage:
        print(format_banner(filter_health), file=sys.stderr, flush=True)

    daily_topic_bundle = build_daily_topic_bundle(
        (NOW_YEAR, NOW_MONTH, NOW_DAY),
        selected_paper_dict,
        usage={
            # NOT [SELECTION] model. That key names an OpenAI catalogue entry and
            # is vestigial on every backend except the legacy one: this run
            # archived "gpt-5.4" while the work was actually done by the llmcall
            # chain. An archive that names a model nobody called is the same
            # class of lie as an empty result that claims nothing was relevant,
            # so report the providers that actually answered.
            "model": (
                CONFIG["SELECTION"]["model"]
                if resolve_backend(CONFIG) == BACKEND_OPENAI
                else f"{resolve_backend(CONFIG)}:{'+'.join(LEDGER.answering_providers()) or 'none'}"
            ),
            "prompt_tokens": total_prompt_tokens,
            "completion_tokens": total_completion_tokens,
            "prompt_cost": total_prompt_cost,
            "completion_cost": total_completion_cost,
            "total_arxiv_papers": len(all_entries),
            "total_scanned_papers": total_scanned_papers,
            "total_relevant_papers": len(selected_paper_dict),
            "filter_health": filter_health.to_dict(),
            "llm": {"backend": describe_backend(CONFIG), **LEDGER.to_dict()},
        },
    )

    # dump filtered & selected papers for debugging
    if CONFIG["OUTPUT"].getboolean("dump_debug_file"):
        with open(OUTPUT_DEBUG_FILE_FORMAT.format("selected_paper_dict.json"), "w") as outfile:
            json.dump(selected_paper_dict, outfile, cls=EnhancedJSONEncoder, indent=4)
        with open(OUTPUT_DEBUG_FILE_FORMAT.format("filtered_paper_dict.json"), "w") as outfile:
            json.dump(filtered_paper_dict, outfile, cls=EnhancedJSONEncoder, indent=4)
        with open(OUTPUT_DEBUG_FILE_FORMAT.format("topic_diagnostics.json"), "w") as outfile:
            json.dump(daily_topic_bundle["diagnostics"], outfile, indent=4)
        with open(OUTPUT_DEBUG_FILE_FORMAT.format("hotspot_paper_bundle.json"), "w") as outfile:
            json.dump(hotspot_paper_bundle, outfile, indent=4)

    if CONFIG["OUTPUT"].getboolean("dump_json"):
        with open(OUTPUT_JSON_FILE_FORMAT.format("output.json"), "w") as outfile:
            json.dump(selected_paper_dict, outfile, indent=4)
        with open(OUTPUT_JSON_FILE_FORMAT.format("daily-papers.json"), "w") as outfile:
            json.dump(daily_topic_bundle, outfile, indent=4)
        with open(OUTPUT_JSON_FILE_FORMAT.format("hotspot-papers.json"), "w") as outfile:
            json.dump(hotspot_paper_bundle, outfile, indent=4)

    if CONFIG["OUTPUT"].getboolean("dump_md"):
        head_table = {
            "html": render_summary_table(
                # What ANSWERED, not what the config nominates. The config key
                # still names an OpenAI catalogue model that this pipeline no
                # longer calls, so printing it credited every digest to a model
                # that never ran. Same string the bundle records in usage.model.
                model=public_model_label(
                    CONFIG["SELECTION"]["model"]
                    if resolve_backend(CONFIG) == BACKEND_OPENAI
                    else f"{resolve_backend(CONFIG)}:{'+'.join(LEDGER.answering_providers()) or 'none'}"
                ),
                prompt_tokens=total_prompt_tokens,
                completion_tokens=total_completion_tokens,
                prompt_cost=total_prompt_cost,
                completion_cost=total_completion_cost,
                total_arxiv_papers=len(all_entries),
                total_scanned_papers=sum(len(area_papers) for area_papers in arxiv_paper_dict.values()),
                total_relevant_papers=len(selected_paper_dict),
            )
        }
        with open(OUTPUT_MD_FILE_FORMAT.format("latest.md"), "w") as f:
            f.write(render_daily_md(all_entries, arxiv_paper_dict, selected_paper_dict, now_date=(NOW_YEAR, NOW_MONTH, NOW_DAY), prompts=(SYSTEM_PROMPT, TOPIC_PROMPT, SCORE_PROMPT, POSTFIX_PROMPT_ABSTRACT), head_table=head_table))

    # only push to slack for non-empty dicts
    if CONFIG["OUTPUT"].getboolean("push_to_slack"):
        if SLACK_KEY is None:
            print("Warning: push_to_slack is true, but SLACK_KEY is not set - not pushing to slack")
        else:
            push_to_slack(selected_paper_dict)

    # copy files
    copy_file_or_dir(OUTPUT_MD_FILE_FORMAT.format("latest.md"), CONFIG["OUTPUT"]["output_path"])
    delete_file_or_dir(os.path.join(CONFIG["OUTPUT"]["output_path"], "latest.md"))
    os.rename(
        os.path.join(CONFIG["OUTPUT"]["output_path"], os.path.basename(OUTPUT_MD_FILE_FORMAT.format("latest.md"))),
        os.path.join(CONFIG["OUTPUT"]["output_path"], "latest.md"),
    )
