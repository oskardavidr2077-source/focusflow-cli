#!/usr/bin/env python3
"""FocusFlow CLI - Zero-dependency terminal focus & task tracker."""

import json
import sys
import time
from pathlib import Path

DATA_FILE = Path.home() / ".focusflow.json"


def load_tasks() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def save_tasks(tasks: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(title: str) -> None:
    tasks = load_tasks()
    tasks.append({"title": title, "done": False, "sessions": 0})
    save_tasks(tasks)
    print(f"[+] Added task: {title}")


def list_tasks() -> None:
    tasks = load_tasks()
    if not tasks:
        print('No tasks yet. Use: python focusflow.py add "Task name"')
        return
    for idx, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"{idx}. [{status}] {task['title']} ({task['sessions']} focus sessions)")


def start_timer(minutes: int = 25) -> None:
    print(f"Focus session started for {minutes} minutes. Press Ctrl+C to stop.")
    try:
        for remaining in range(minutes * 60, 0, -1):
            mins, secs = divmod(remaining, 60)
            sys.stdout.write(f"\rTime remaining: {mins:02d}:{secs:02d}")
            sys.stdout.flush()
            time.sleep(1)
        print("\n[!] Focus session complete!")
    except KeyboardInterrupt:
        print("\nSession paused.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        list_tasks()
    elif sys.argv[1] == "add" and len(sys.argv) > 2:
        add_task(" ".join(sys.argv[2:]))
    elif sys.argv[1] == "focus":
        duration = int(sys.argv[2]) if len(sys.argv) > 2 else 25
        start_timer(duration)
    else:
        print("Usage: python focusflow.py [add <task> | focus <minutes>]")
