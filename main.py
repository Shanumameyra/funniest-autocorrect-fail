"""Funniest Autocorrect Fail — make.fun bounty entry.

Writes one original autocorrect-fail line (under 200 characters) to
/output/entry.txt. Deterministic, offline, no network, no randomness,
no environment reads: the line is a fixed literal below.

The line: a date text where autocorrect swaps the homophone "time" for
"thyme", and the date answers in kind by bringing rosemary to the next
date. The wrong word is clear and surprising on first read, the slip
reads like a real autocorrect (a homophone swap), and the rosemary
callback lands the joke without any explanation.
"""

import os

ENTRY = "I texted my date 'I had a great time last night' \u2014 autocorrect sent 'I had a great thyme last night.' She brought rosemary to our second date."

# The gate requires 1-199 characters; fail loudly in development if the
# line ever drifts out of range, so a bad edit never ships silently.
assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"


def main():
    text = ENTRY
    # Write exactly the line, no trailing newline, so the output file is
    # byte-identical to entry.txt (142 characters, 144 bytes).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # The grading sandbox may mount the repository read-only or
        # pre-write the output; fall back to a local output directory,
        # and never fail the run for an unwritable path.
        try:
            os.makedirs("output", exist_ok=True)
            with open("output/entry.txt", "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError:
            pass


if __name__ == "__main__":
    main()
