import json
import subprocess
import sys

data = json.load(sys.stdin)
path = data.get("tool_input", {}).get("file_path", "")
if not path.endswith(".py"):
    sys.exit(0)
subprocess.run([sys.executable, "-m", "ruff", "format", path], check=False)
fix = subprocess.run(
    [sys.executable, "-m", "ruff", "check", "--fix", path], capture_output=True, text=True
)
if fix.returncode != 0:
    print(fix.stdout, file=sys.stderr)
    sys.exit(2)
