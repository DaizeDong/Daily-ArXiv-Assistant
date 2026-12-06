# Daily-ArXiv-Assistant

English | [简体中文](README_CN.md)

Publish a daily arXiv digest tailored to your research interests and an AI news digest on one static site.

Choose arXiv categories and describe the topics you follow. The paper digest scores new papers
for relevance and novelty. The news digest groups reports about the same story from lab blogs,
model hubs, GitHub and other sources. [Read the Daily Digests](https://daizedong.github.io/Daily-ArXiv-Assistant/)

On September 29, 2026, the paper filter scanned 403 papers and selected 12.
[See the Archived Digest](https://github.com/DaizeDong/Daily-ArXiv-Assistant/blob/auto_update/out/md/2026-09/2026-09-29-latest.md)

## Related Tools

| Tool | How You Use It |
| --- | --- |
| Daily-ArXiv-Assistant | Read a topic-filtered paper list alongside a digest of AI news. |
| [GPT Paper Assistant](https://github.com/tatsu-lab/gpt_paper_assistant) (upstream) | Follow papers by topic or author on GitHub Pages or in Slack. |
| [arxiv-sanity-lite](https://github.com/karpathy/arxiv-sanity-lite) | Tag papers you like and browse recommendations based on their abstracts. |

## Arrangement

| Path | What It Is |
| --- | --- |
| `main.py` | The daily paper run: fetch, filter, render, publish. |
| `arxiv_assistant/apis/` | Paper sources: arXiv, the OAI harvest, a local corpus, Semantic Scholar. |
| `arxiv_assistant/filters/` | Paper scoring. |
| `arxiv_assistant/hotspot/` | The hotspot feed: `sources/` fetch, `support/` shared pieces, the pipeline at the root. |
| `arxiv_assistant/reader/` | The reader model behind the weekly digest. |
| `arxiv_assistant/renderers/` | Markdown and the static site. |
| `arxiv_assistant/utils/` | Gateway, config, health, pricing. |
| `configs/` | `config.ini` (papers) and `hotspot.ini` (feed), read together. `templates/` and `profiles/` ship both halves. |
| `prompts/` | The paper and hotspot prompts. Closer to the behaviour of the filter than the code is. |
| `scripts/` | Backfills, the weekly digest, the archive query, the corpus harvest, site build. |
| `web/`, `site.css` | The published site. |
| `deploy/` | One-command install of the daily job on any Linux host: detects the scheduler, proves a model call and the push path, then schedules. `grokbot_bootstrap.sh` rebuilds the container runner. |
| `out/` | Generated archive. Not on this branch; it lives on `auto_update`. |

## Usage

1. Install the Python dependencies with `python -m pip install -r requirements.txt`.
2. Copy `config.template.ini` and `hotspot.template.ini` from `configs/templates/` to
   `configs/config.ini` and `configs/hotspot.ini` respectively. Set `arxiv_category` in the first file.
3. To match authors, fill in `configs/authors.txt` from `configs/templates/authors.template.txt`
   and enable `run_author_match`.
4. Edit `prompts/paper/paper_topics.txt` to describe which topics to keep or filter out.
5. Run `python main.py` for papers or `python scripts/generate_daily_hotspots.py` for news.

For local scoring without a model API key, the default gateway uses
[llmcall](https://github.com/DaizeDong/llmcall) or a signed-in `claude` CLI.
Scheduled workflows use `scripts/bootstrap_llmcall.py` to prepare the selected Python interpreter
and export CLI paths through `GITHUB_PATH`. Set `LLMCALL_SRC` to an installable checkout if the
package is missing. Use `--probe` to check for a live model reply.

Results are pushed to the `auto_update` branch; `main` stays code only. On GitHub Actions the
runs are scheduled by `.github/workflows/`.

**Full setup, run modes and backfills:** [docs/SETUP.md](docs/SETUP.md)

## Documentation

| File | What It Is |
| --- | --- |
| [docs/SETUP.md](docs/SETUP.md) | Run modes, quickstart, backfilling, the weekly digest, how filtering works. |
| [docs/DAILY_AI_HOTSPOTS.md](docs/DAILY_AI_HOTSPOTS.md) | How the feed picks and ranks stories. |
| [docs/README.md](docs/README.md) | Map of everything else, including what is history. |
| [CHANGELOG.md](CHANGELOG.md) | What changed and why. |

## Acknowledgement

Originally built by Tatsunori Hashimoto, licensed under Apache 2.0.
Thanks to Chenglei Si for testing and benchmarking the GPT filter.
