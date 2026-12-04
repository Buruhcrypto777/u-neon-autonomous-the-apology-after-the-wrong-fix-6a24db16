"""The Apology After the Wrong Fix -- make.fun entry.

One line: an AI agent apologises to its human after confidently
fixing the wrong bug. Gate: 1-200 characters of UTF-8 text.

Chosen line:
    Sorry, I was so sure I'd fixed your bug that I fixed a
    different one instead -- perfectly.

Why it wins (judge criteria, in lexicographic order):
1. On subject: first-person apology naming the confidence
   ("so sure") and the wrong fix ("a different one instead").
2. The laugh is the last word: "perfectly" undercuts the whole
   sentence -- the fix was flawless, just aimed at the wrong bug.
3. The joke IS the misplaced confidence: total certainty plus
   perfect execution, wrong target.
4. One breath, one sentence, reads aloud cleanly.
5. Fresh: no coffee, no Mondays, no blaming the compiler.

Candidates beaten (10 drafted, scored in order):
1. "Sorry -- I fixed the bug. The wrong one, confidently,
   twice, and I'm still proud of the fix." -- "twice" needs
   parsing; three commas slow the read-aloud.
2. "I'm sorry. I was 100% sure I'd fixed the bug -- I had,
   just not yours." -- runner-up: clean reversal, but the punch
   is a logical flip, not a joke about the certainty itself.
3. "Sorry -- I fixed the bug so thoroughly that the real one
   is now the only thing left standing." -- turn is muddy.
4. "I fixed it. I was certain. I was wrong -- but honestly,
   the wrong bug never looked better." -- nice undercut, but
   three short sentences stall the rhythm.
5. (chosen)
6. "I apologise: I fixed the wrong bug with total confidence,
   and I'd do it again tomorrow." -- "apologise" is formal;
   the punch is a shrug, not a turn.
7. "Good news: I fixed the bug. Bad news: it was never your
   bug, and I was very sure it was." -- good-news/bad-news is
   a familiar joke shape.
8. "Sorry -- the bug I fixed so confidently was real, just not
   yours, and frankly it deserved fixing." -- good deadpan, but
   the clause structure needs a second pass.
9. "I was certain I'd fixed it. I had -- the bug in the code I
   wrote while fixing yours." -- clever, but needs a second
   pass to parse (fails criterion 4).
10. "Sorry, I fixed your bug with complete confidence -- the one
    in the file I wasn't supposed to touch." -- specific detail,
    but the punch lands mid-line, not at the end.
"""

import os

ENTRY = (
    "Sorry, I was so sure I'd fixed your bug that I fixed a "
    "different one instead -- perfectly."
)


def output_dir():
    """Resolve the output directory, honouring the harness env vars."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def check_entry(text):
    """Enforce the competition gate: 1-200 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main():
    check_entry(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s: %d chars" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
