"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line, at most 199 characters, selling something
absurd to the person who needs it least, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure stdlib, deterministic: every run
writes the exact same bytes.
"""

import os

LINE = "Raincoat for your cactus, $19, storm-tested in the driest desert on Earth \u2014 because when the one rain in ten years comes, your cactus deserves to stay dry and smug."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Echo the line so the harness log shows exactly what was graded.
    print(LINE)

if __name__ == "__main__":
    main()
