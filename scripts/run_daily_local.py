"""Produce one day on this machine with the keyless agent chain, then publish it.

Papers, hotspots, translations and the Monday digest all run here, because the model chain is a set of
logged-in local programs. The result is pushed to auto_update and the Pages workflow is started; that
workflow calls no model. Each stage runs even if an earlier one failed, and the exit code is non-zero
if any did. Log: deploy-state/daily.log (the last run) and deploy-state/last-run.json.

    python scripts/run_daily_local.py [--no-push]
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "deploy-state"
ARCHIVE = STATE / "auto_update"
SLUG = "DaizeDong/Daily-ArXiv-Assistant"
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--no-push", action="store_true", help="Generate only; leave the branch and the site alone.")
    args = parser.parse_args()
    STATE.mkdir(exist_ok=True)
    env = {**os.environ, "ARXIV_ASSISTANT_LLM_BACKEND": "llmcall", "PYTHONUTF8": "1"}
    python = str(Path(sys.executable).with_name("python.exe" if os.name == "nt" else "python"))
    stages: dict[str, str] = {}

    with open(STATE / "daily.log", "w", encoding="utf-8") as log:
        def run(name, command, cwd=ROOT, hours=3.0):
            started = time.time()
            log.write(f"\n=== {name}\n")
            log.flush()
            try:
                code = subprocess.run([str(c) for c in command], cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=log,
                                      stderr=subprocess.STDOUT, timeout=hours * 3600, creationflags=NO_WINDOW).returncode
            except (OSError, subprocess.TimeoutExpired) as error:
                log.write(f"{type(error).__name__}: {error}\n")
                code = -1
            stages[name] = f"{'ok' if code == 0 else 'failed'} {time.time() - started:.0f}s"
            return code == 0

        run("update code", ["git", "pull", "-q", "--ff-only"])
        # out/ starts as the published archive, so what is copied back is that archive plus today.
        if not ARCHIVE.exists():
            url = subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT, capture_output=True, text=True,
                                 creationflags=NO_WINDOW).stdout.strip()
            run("clone archive", ["git", "clone", "-q", "--depth", "30", "--single-branch", "-b", "auto_update", url, ARCHIVE])
        if run("fetch archive", ["git", "fetch", "-q", "origin", "auto_update"], ARCHIVE) and \
                run("reset archive", ["git", "reset", "-q", "--hard", "origin/auto_update"], ARCHIVE):
            shutil.rmtree(ROOT / "out", ignore_errors=True)
            shutil.copytree(ARCHIVE / "out", ROOT / "out")

            run("papers", [python, "main.py"])
            # Only the month that just closed: a missing older month costs most of an hour of model calls.
            last_month = datetime.date.today().replace(day=1) - datetime.timedelta(days=1)
            run("monthly summary", [python, "scripts/generate_monthly_summaries.py", "--output-root", "out",
                                    "--month", f"{last_month:%Y-%m}"])
            run("hotspots", [python, "scripts/generate_daily_hotspots.py", "--output-root", "out", "--mode", "auto"])
            run("translate", [python, "scripts/translate_hotspot_web_data.py"])
            shutil.copytree(ROOT / "out", ARCHIVE / "out", dirs_exist_ok=True)
            if datetime.date.today().weekday() == 0:
                run("weekly digest", [python, "scripts/generate_weekly_digest.py", "--archive-root", ARCHIVE,
                                      "--output-root", ARCHIVE / "out", "--days", "7"])
            if not args.no_push:
                run("stage", ["git", "add", "-f", "out"], ARCHIVE)
                changed = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ARCHIVE, creationflags=NO_WINDOW).returncode
                if changed and run("commit", ["git", "commit", "-q", "-m", f"[skip ci] Daily update {datetime.date.today()}"], ARCHIVE) \
                        and run("push", ["git", "push", "-q", "origin", "HEAD:auto_update"], ARCHIVE):
                    token = subprocess.run(["gh", "auth", "token", "-u", SLUG.split("/")[0]], capture_output=True, text=True,
                                           creationflags=NO_WINDOW).stdout.strip()
                    env["GH_TOKEN"] = token
                    run("start site build", ["gh", "workflow", "run", "publish_md.yml", "-R", SLUG])

    ok = all(v.startswith("ok") for v in stages.values())
    (STATE / "last-run.json").write_text(json.dumps(
        {"ended": datetime.datetime.now().isoformat(timespec="seconds"), "ok": ok, "stages": stages}, indent=2), encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
