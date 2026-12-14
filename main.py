"""Name a Tiny Holiday for Today.

Writes one tiny invented holiday to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
ENTRY_OUT / MAKEFUN_OUTPUT_DIR override the path for local testing
only; the judged run uses the default.
"""
import os

LINE = (
    "Monday in Miniature: do one ordinary thing half-size today\u2014"
    "tiny toast, a short brave email, a walk to the corner and back."
)


def output_path() -> str:
    if os.environ.get("ENTRY_OUT"):
        return os.environ["ENTRY_OUT"]
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    # Gate self-check: fail loudly rather than submit an invalid line.
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    out = output_path()
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
