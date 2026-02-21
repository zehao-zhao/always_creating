#!/usr/bin/env python3
"""Daily autonomous builder bot.

Creates between min/max commits by appending incremental work logs and committing
changes one-by-one. This is a baseline infrastructure script that can be upgraded
with LLM APIs, MCP tools, and agent workers.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "daily"
STATUS_FILE = ROOT / "data" / "status.json"

IDEA_PROMPTS = [
    "Niche CRM automation for small agencies",
    "AI assistant for local business review replies",
    "Lead qualification workflow for solo consultants",
    "Automated proposal generator for freelancers",
    "Customer support copilot with ticket triage",
    "Micro-SaaS for recurring invoice follow-ups",
    "Cold outreach optimizer with persona variants",
    "Internal wiki QA bot for small startups",
    "No-code KPI digest generator for founders",
    "Voice-of-customer summarizer from call transcripts",
]


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, cwd=ROOT)


def env_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    return int(value)


def choose_commit_count() -> int:
    min_commits = env_int("BOT_MIN_COMMITS", 1)
    max_commits = env_int("BOT_MAX_COMMITS", 20)
    if min_commits < 1:
        raise ValueError("BOT_MIN_COMMITS must be >= 1")
    if max_commits < min_commits:
        raise ValueError("BOT_MAX_COMMITS must be >= BOT_MIN_COMMITS")
    return random.randint(min_commits, max_commits)


def daily_file(run_date: dt.date) -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return DATA_DIR / f"{run_date.isoformat()}.md"


def append_log_entry(file_path: Path, idx: int, total: int, identity: str) -> str:
    idea = random.choice(IDEA_PROMPTS)
    timestamp = dt.datetime.utcnow().isoformat(timespec="seconds") + "Z"
    entry = (
        f"## Commit {idx}/{total}\n"
        f"- Timestamp (UTC): {timestamp}\n"
        f"- Bot: {identity}\n"
        f"- Focus: {idea}\n"
        "- Next Action: Convert this into a testable offer and distribution experiment.\n\n"
    )
    with file_path.open("a", encoding="utf-8") as f:
        f.write(entry)
    return idea


def update_status(run_date: dt.date, total_commits: int) -> None:
    STATUS_FILE.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "last_run_date": run_date.isoformat(),
        "last_commit_target": total_commits,
        "updated_at_utc": dt.datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }
    STATUS_FILE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-date", type=str, default=dt.date.today().isoformat())
    args = parser.parse_args()

    run_date = dt.date.fromisoformat(args.run_date)

    seed = os.getenv("BOT_SEED")
    if seed is not None:
        random.seed(seed)

    identity = os.getenv("BOT_IDENTITY", "always-creating-bot")
    total_commits = choose_commit_count()

    file_path = daily_file(run_date)
    if not file_path.exists():
        file_path.write_text(f"# Daily Build Log: {run_date.isoformat()}\n\n", encoding="utf-8")

    for idx in range(1, total_commits + 1):
        focus = append_log_entry(file_path, idx, total_commits, identity)
        update_status(run_date, total_commits)
        run(["git", "add", str(file_path), str(STATUS_FILE)])
        run(
            [
                "git",
                "commit",
                "-m",
                f"bot: day {run_date.isoformat()} progress {idx}/{total_commits} ({focus})",
            ]
        )

    print(f"Created {total_commits} commit(s) for {run_date.isoformat()}.")


if __name__ == "__main__":
    main()
