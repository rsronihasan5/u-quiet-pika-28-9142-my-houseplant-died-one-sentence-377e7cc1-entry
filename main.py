"""One sentence: a houseplant's excuse for dying while its owner was away.

Ten candidates were drafted and judged strictly against the brief: plant's
own voice, holiday neglect, one clean surprise, no stock plant puns, and a
joke that lands fast in a single sentence of at most 200 characters.

Candidates considered:
 1. I held on for nine days, but when your cat claimed my soil as a litter
    tray and the neighbour praised my "autumn colours", I formally resigned.
 2. In my defence, you left me with a man who mistook my pot for an ashtray,
    my leaves for coasters, and "water twice a week" for a rumour.
 3. I survived drought, darkness and your singing, but being watered once
    with cold coffee by a stranger who whispered "grow, you little freak"
    was my limit.
 4. Please note I did not wilt, I staged a slow, leaf-by-leaf protest after
    you replaced me with a plastic fern "so the house wouldn't look sad".
 5. I was fine until your neighbour moved me into the bathroom "for
    humidity", shut the door, and left me to contemplate the toilet brush
    for a fortnight.
 6. Technically I didn't die while you were away; I died the moment you
    called plants "basically furniture" and packed a suitcase bigger than
    my pot.
 7. I didn't give up, I was evicted by fungus gnats who moved in while you
    were gone and started charging my roots rent.
 8. My last words were "tell the cactus I never liked him", right after
    your holiday sitter fed me ice cubes and wished me luck like a
    houseplant in a survival show.
 9. I didn't die, I just stopped photosynthesizing out of spite after your
    neighbour watered me with flat lemonade and called it "a holiday treat".
10. The winner below: one petty, visual joke instead of three stacked ones.
"""

import os

ENTRY = (
    "You call it dying; I call it matching the energy of someone who left "
    "a thirsty fern beside a full watering can \u201cas motivation\u201d and went "
    "on holiday."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
