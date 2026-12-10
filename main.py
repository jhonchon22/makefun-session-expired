"""Your Session Has Expired — make.fun bounty entry.

Writes exactly one line to /output/entry.txt (the file the judge compares).
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

LINE = "Session expired: for security, we've forgotten you completely, so please re-enter the password you created specifically to never have to remember."


def validate(line: str) -> str:
    """Gate check: one line, within the contest length limit, not blank.

    The line must land in a single sentence, so a stray newline
    or an over-long line fails loudly here instead of at grading.
    """
    text = line.strip()
    if "\n" in text or not 1 <= len(text) <= 199:
        raise ValueError(f"line must be 1-199 chars on one line, got {len(text)}")
    return text


def main() -> None:
    text = validate(LINE)
    print(text)
    import os
    from pathlib import Path

    # Grader contract: the judge compares /output/entry.txt, and
    # MAKEFUN_OUTPUT_DIR is where that directory lives outside it.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
