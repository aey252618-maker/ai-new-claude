#!/usr/bin/env python3
"""Session logger hook — fires PostToolUse, skips Read/Grep/Glob."""
import json, sys, os
from datetime import datetime

SKIP_TOOLS = {"Read", "Grep", "Glob"}

def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    tool_name = data.get("tool_name", "")
    if tool_name in SKIP_TOOLS:
        sys.exit(0)

    tool_input = data.get("tool_input", {})
    log_dir = os.path.join(os.path.dirname(__file__), "..", "logs")
    os.makedirs(log_dir, exist_ok=True)

    date_str = datetime.now().strftime("%Y-%m-%d")
    log_path = os.path.join(log_dir, f"session_{date_str}.log")

    ts = datetime.now().strftime("%H:%M:%S")
    summary = str(tool_input)[:120].replace("\n", " ")
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] {tool_name}: {summary}\n")

if __name__ == "__main__":
    main()
