"""Last Slice, One Line — make.fun entry.

Writes one line in the voice of the last slice of pizza left in the box
that nobody took, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).
Standard library only. Deterministic: the same line every run.
"""
import os

LINE = (
    "They ate my friends, took my pepperoni, and shut the lid — "
    "I'm the last witness, and the fridge light is my lawyer."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
