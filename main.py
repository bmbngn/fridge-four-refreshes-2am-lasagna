#!/usr/bin/env python3
"""Fourth refresh since 2 AM and the lasagna still hasn't posted an update.

One sentence a smart fridge would drop in the family group chat after
the fourth 2 AM door opening, at most 180 characters, written to
/output/entry.txt (an optional first argument overrides the path for
local testing). The judge is a late-night comedy writer weighing, in
order: staying on the premise, punchline timing, relatable 2 AM
specificity, originality, and clean family-friendly wording.

Design notes. The obvious angles in a field of thousands are diet
shame ("the cake can see you"), the fridge as a disappointed parent,
and the fridge threatening to tell. This line takes a derived angle
instead: the fridge has watched the ritual so often that it reads the
door opening for what it really is -- refreshing a feed. Nobody at
2 AM opens the fridge four times because the contents might have
changed; they open it the way they pull down on a timeline, hoping
something new has appeared. The fridge, being smart, has noticed,
and it reports back in the only language the refresher speaks.

That framing carries every criterion at once:

  * Premise in the first five words: "Fourth refresh since 2 AM"
    states the fourth opening and the hour before the joke even
    starts, so the line can never be mistaken for a generic kitchen
    gag.
  * Specificity a reader recognises: the leftover lasagna is the
    exact dish people stare at on the third visit, and the cheesecake
    is the one they were pretending not to look for.
  * Punchline last: the sentence builds through two foods that have
    failed to update and lands on "not going live either", the turn
    arriving in the final words the way a chat message should.
  * Originality: a fridge complaining that its contents have not
    posted is a fresh voice -- not a scold, not a diet joke, just a
    feed with nothing new on it, which is also literally true.

One sentence, clean wording, every word earning its place.
"""

import sys

ENTRY = (
    "Fourth refresh since 2 AM: the leftover lasagna still hasn't "
    "posted an update, and the cheesecake is not going live either."
)
MAX_CHARS = 180


def validate(text: str) -> None:
    """Gate and brief checks, run before anything is written.

    The sealed scorer accepts 1 to 180 UTF-8 characters. The brief
    demands exactly one sentence, the fourth-opening-at-2-AM premise
    stated outright, and the punchline in the final words, so those
    are asserted structurally: one full stop and it ends the line,
    the premise tokens appear in the opening clause, and the closing
    phrase is the last thing read. A later edit that adds a second
    sentence, buries the premise, or moves the turn earlier raises
    here instead of quietly shipping a weaker line.
    """
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("must be exactly one sentence")
    opening = text.split(":", 1)[0]
    for token in ("Fourth", "2 AM"):
        if token not in opening:
            raise ValueError(f"premise token missing from opening: {token}")
    for token in ("leftover lasagna", "posted an update", "cheesecake"):
        if token not in text:
            raise ValueError(f"missing specific detail: {token}")
    if not text.endswith("not going live either."):
        raise ValueError("punchline must land in the final words")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
