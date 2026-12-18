import json
import sys

data = json.load(sys.stdin)
command = data.get("tool_input", {}).get("command", "")
for risky in ("rm -rf", "git reset --hard", "git clean -f"):
    if risky in command:
        print(
            f"Blocked by the TaskFlow hook: {risky} is not allowed. Ask the user first.",
            file=sys.stderr,
        )
        sys.exit(2)
