#!/usr/bin/env python3
"""Pre-bash safety check — blocks dangerous patterns, fires PreToolUse."""
import json, sys, re

DANGER_PATTERNS = [
    (r"rm\s+-rf", "rm -rf"),
    (r"Remove-Item\s+.*-Recurse.*-Force", "Remove-Item -Recurse -Force"),
    (r"git\s+push\s+--force", "git push --force"),
    (r"git\s+reset\s+--hard", "git reset --hard"),
    (r"DROP\s+TABLE", "DROP TABLE"),
    (r"TRUNCATE\s+TABLE", "TRUNCATE TABLE"),
    (r"format\s+[Cc]:", "format C:"),
    (r"supabase\s+db\s+reset", "supabase db reset"),
    (r"npx\s+supabase\s+db\s+reset", "npx supabase db reset"),
]

def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    tool_input = data.get("tool_input", {})
    command = tool_input.get("command", "") or tool_input.get("cmd", "")

    for pattern, label in DANGER_PATTERNS:
        if re.search(pattern, command, re.IGNORECASE):
            print(f"⚠️  Dangerous command detected: [{label}] — please confirm before proceeding.", flush=True)
            sys.exit(2)

if __name__ == "__main__":
    main()
