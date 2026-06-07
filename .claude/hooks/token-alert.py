#!/usr/bin/env python3
"""Token usage alert hook — fires on Stop event."""
import json, sys, os
from datetime import datetime

def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    usage = data.get("usage", {})
    input_tokens = usage.get("input_tokens", 0)
    cache_read = usage.get("cache_read_input_tokens", 0)
    cache_create = usage.get("cache_creation_input_tokens", 0)
    context_window = 200000

    total_used = input_tokens + cache_read + cache_create
    pct = (total_used / context_window) * 100 if context_window > 0 else 0

    log_dir = os.path.join(os.path.dirname(__file__), "..", "logs")
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(os.path.dirname(__file__), "token_usage.log")

    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] tokens={total_used} ({pct:.1f}%)\n")

    if pct >= 85:
        print(f"🔴 CRITICAL — context {pct:.0f}% full. Run /compact now!", flush=True)
    elif pct >= 60:
        print(f"🟡 Warning — context {pct:.0f}% full. Watch usage.", flush=True)

if __name__ == "__main__":
    main()
