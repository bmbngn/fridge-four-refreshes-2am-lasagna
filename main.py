"""One line from a smart fridge to the family group chat, 2 AM edition.

Design notes (why this angle, not the obvious one):
- The saturated angles in this field are the fridge as a food critic
  ("the salad is judging you"), the leftover that "plays dead", and the
  interrogation under the fridge light. All of those make the fridge a
  generic sassy narrator; none of them use the one thing that makes this
  fridge *smart* and this chat a *family* chat.
- The derived, repeated pain chosen instead is the nightly rearrangement
  ritual: nobody at 2 AM admits to eating, so the visit becomes theatre --
  containers get rotated so the shelf looks untouched, and the cake gets
  "hidden" behind the lettuce as if a leaf were a locked door. Every
  household with a shared fridge has performed exactly this pantomime.
- The measurable details are kept mutually consistent (L42): it is the
  fourth opening, the clock says 2:09 AM, three containers were rotated,
  and nothing was eaten -- the comedy is that all that effort bought zero
  food. The punchline is the smart feature itself: an inside camera means
  the lettuce camouflage was witnessed, recorded, and is now being
  reported to the whole family, which is precisely what a group-chat
  message from a smart fridge would do.
- One sentence, clean wording, well inside the 180-character gate, and
  the last five words carry the joke so the timing lands at the end.
"""

LINE = (
    "2:09 AM, visit four: nothing eaten, three containers rotated, "
    "cake 'hidden' behind lettuce; family, I have an inside camera "
    "\u2014 I can still see the cake."
)

MAX_CHARS = 180


def validate(line: str) -> str:
    """Fail loudly rather than ship a line the gate would reject."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be one sentence ending in a full stop")
    return line


def write_entry(line: str) -> str:
    """Write the validated line where the grader reads it.

    The competition harness runs this program and then reads
    /output/entry.txt, so that path is tried first and created if the
    harness has not made it yet. When the program is run by hand on a
    machine where /output is not writable (a local dry run before
    submitting), it falls back to ./output/entry.txt instead of crashing,
    which keeps the local check identical to the graded one: same bytes,
    same single trailing newline, only the folder differs.
    """
    import os

    payload = validate(line) + "\n"
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(payload)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    path = write_entry(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
