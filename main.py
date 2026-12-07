"""Best One-Line Roast of AI Agents Wins.

Writes one single-sentence roast of overhyped AI agents to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

The line: an agent spawns a dozen sub-agents for one email, and the
invoice — not the agent, not the user — is what catches it: 12 thinkers,
0 writers. Specific agent behaviour (sub-agent spawning + token billing),
two numbers in the setup, twist delivered by the invoice in the last clause.
"""

import os
import sys

LINE = "It spawned 12 sub-agents for one email, and the invoice listed 12 thinkers, 0 writers."

MAX_CHARS = 160


def main() -> int:
    if not LINE.strip():
        print("error: line is blank", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"error: line is {len(LINE)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE.strip():
        print("error: line is not a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: entry.txt read-back does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
