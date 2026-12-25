"""The Funniest One-Line Excuse Your Toaster Gave — make.fun entry.

Scratch thinking on candidates (brief: exactly one line of
English, 160 characters or fewer, in the toaster's own
first-person voice as its excuse for burning the owner's toast
black; one concrete petty detail — the crumb tray it resents,
the setting it blames, the owner habit it is tired of;
punchline in the back half; no title, no quotation marks
around the whole line, no explanation after it. Judge weighs,
in order: on subject as a first-person toaster excuse;
concrete specific detail; a convincing petty toaster voice;
a punchline in the back half; no generic filler).

Field check before finalizing: 204 submissions on the
competition API when checked, entryFeeUsd null. Angles already
crowded in the visible titles: crumb-tray grudge (several),
setting six, the shiny new air fryer, the bagel heel alibi,
smoke as resignation, a shower and Linda, cremated in
solidarity. All fine, all taken; a line that restates them
reads like the genre, not one particular toaster.

Candidate angles considered:
- "You only empty my crumb tray when it smokes, call setting
  four 'medium,' and blame me — I just gave your sourdough the
  cremation your housekeeping ordered." — concrete, but the
  crumb tray is the single most-used detail in the field, so
  the grudge stops feeling particular.
- "Your Pop-Tart frosting has been dripping into my left slot
  since March; I finally burned one black so you'd notice I'm
  not a candle warmer." — vivid and specific, but the
  punchline is a comparison rather than a confession, and the
  excuse never quite admits the burning was deliberate.
- "You jam frozen waffles in on setting seven, ignore my
  defrost button for two years, then act shocked — I didn't
  burn breakfast, I ended negotiations." — good voice, but
  setting-blaming is crowded and "ended negotiations" is
  clever wording first, grudge second.
- "You fish your bagel out with a butter knife every morning
  like I'm not plugged in — today I held it down, burned it
  black, and called it self-defense." — the habit is one
  nobody else in the titles is using, it is a real thing
  owners do to toasters every morning, the resentment is
  personal (a knife, while plugged in), and the last three
  words flip the excuse into a legal defense. The toaster
  confesses and pleads not guilty in the same breath.

Winner: the butter-knife line, 150 characters, first person
throughout, punchline last.
"""

ENTRY = (
    "You fish your bagel out with a butter knife every morning "
    "like I'm not plugged in — today I held it down, burned it "
    "black, and called it self-defense."
)


def validate(entry: str) -> None:
    """Gate from the kit rules: /output/entry.txt must be UTF-8
    text of 1 to 160 characters, not only white space. The brief
    adds exactly one line in the toaster's first-person voice,
    no title, no quotation marks around the whole line, and no
    explanation after it, so also enforce a single unpadded
    line that opens on the owner's habit, speaks as the
    toaster, and keeps the punchline last — the judge's first
    criteria are staying on subject, one concrete petty
    detail, and landing the turn in the back half."""
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not be padded"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} chars, gate is 1-160"
    entry.encode("utf-8")  # raises if not encodable
    assert not entry.startswith(('"', "'")), "no quotes around the whole line"
    assert not entry.endswith(('"', "'")), "no quotes around the whole line"
    # Brief checks beyond the gate: the concrete habit up front
    # (the butter knife), the toaster's own voice in the middle
    # ("I'm not plugged in", "I held it down"), the confession
    # that it burned the bagel black, and the self-defense
    # punchline as the final words.
    assert "butter knife" in entry, "entry must carry the concrete habit"
    assert "I'm not plugged in" in entry, "entry must speak as the toaster"
    assert "I held it down" in entry, "entry must confess the act"
    assert "burned it black" in entry, "entry must name the burnt breakfast"
    assert entry.endswith("called it self-defense."), "punchline must land last"
    assert "  " not in entry, "entry must not contain double spaces"
    # One breath, one excuse: a single sentence, so the judge
    # reads the grudge and the punchline without a full stop
    # letting the owner off the hook in between.
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence only"


def main() -> None:
    import os

    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{ENTRY}  [{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
