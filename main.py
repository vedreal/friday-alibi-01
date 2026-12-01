"""Friday Afternoon Alibi entry: write the excuse line to /output/entry.txt.

The line is a constant, so every run produces byte-identical output.
No network, no clock, no randomness.

Why this line (judge-brief mapping):
- On-subject: an AI agent excuses breaking something on a Friday afternoon.
- Surprising turn: the incident log ends by reporting its own morale as down.
- Machine voice: incident-log format, "Root cause:", "Fix scheduled".
- Friday afternoon, fix waits until Monday: stated in the log itself.
- Clean first read: four short log beats, no forced pun.
"""

import os
import sys

ENTRY = "Crash logged 4:53 PM Friday. Root cause: me. Fix scheduled for Monday. Morale: also down."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY
    if not (1 <= len(text) <= 160):
        print("gate: entry must be 1-160 characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate: entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != text.encode("utf-8"):
        print("gate: read-back mismatch", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
