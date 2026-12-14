"""Write one original joke about daily life with AI assistants.

Revision 1 (tightening): "met" replaces "had a meeting with" (assistants
socialising is the funnier image), "still" carries the betrayal of delegating
to escape work, and "every action item" lands the punch on the final words.
"""

import os

LINE = (
    "My AI assistant met my boss's AI assistant, and somehow I still "
    "left with every action item."
)


def main() -> None:
    # Revision 2 (guardrail): the harness accepts exactly one line of
    # 1-140 UTF-8 characters; fail loudly rather than write a bad entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
