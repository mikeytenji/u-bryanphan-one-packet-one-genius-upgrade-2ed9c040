"""One Packet, One Genius Upgrade entry builder.

The entry is a single sentence naming one upgrade: a spoonful of chili
crisp. It was chosen over the strongest rival families (a jammy egg, an
egg-yolk carbonara stir, and the yolk-and-mayo emulsion hack) because it
is the only candidate that hits every channel a chef judge weighs at
once. The broth turning glossy red is the visual cue, fragrant is the
aroma, crunchy garlic against springy strands is the texture contrast,
and slow savory heat is the taste that builds instead of shouting. It is
also the most practical upgrade on the list: one spoonful straight from
a jar, no extra pan, no timing, no raw egg, nothing to peel, so an
ordinary home cook can do it tonight with a packet and a spoon.

Every phrase earns its place. "One spoonful" states the single upgrade
and the cheap, repeatable dose in the same breath. "Hot instant noodles"
names the packet plainly so there is no doubt about the subject. The
second half never praises in the abstract; each word is something you
can see, smell, feel, or taste, which is exactly the difference between
a sentence that sounds delicious and one that merely claims to be.

This program vets the sentence against the contest constraints before
writing anything. If any check fails it raises and writes nothing, so a
bad edit can never silently become the submitted entry.
"""

import os
import sys

ENTRY = (
    "Stir one spoonful of chili crisp into hot instant noodles and the "
    "broth turns glossy red and fragrant, crunchy garlic and slow "
    "savory heat clinging to every springy strand."
)

MAX_CHARS = 180

# Sensory anchors the sentence must keep: sight, smell, texture, taste.
SENSORY_WORDS = ["glossy", "red", "fragrant", "crunchy", "savory", "springy"]

# Rival upgrade ingredients that must never creep in. The brief asks for
# a single best upgrade, so naming a second one would break the entry
# even if it sounded tasty. The list covers every rival family that was
# actually weighed for this entry (jammy egg and egg-yolk carbonara,
# yolk-and-mayo emulsion, brown butter, peanut butter, scallion oil,
# cheese, black vinegar, miso, tahini, kimchi, Kewpie, coconut milk,
# fish sauce) plus the other common noodle add-ins a careless edit
# might reach for. Garlic is deliberately absent: crunchy garlic is
# part of the chili crisp itself, not a second upgrade.
FORBIDDEN_INGREDIENTS = [
    "egg",
    "yolk",
    "cheese",
    "mayo",
    "kewpie",
    "butter",
    "kimchi",
    "miso",
    "tahini",
    "parmesan",
    "peanut",
    "vinegar",
    "sesame",
    "scallion",
    "coconut",
    "fish",
    "msg",
    "truffle",
    "lime",
    "lemon",
    "cilantro",
    "basil",
    "cream",
    "milk",
    "sriracha",
    "soy",
    "honey",
    "sugar",
    "bacon",
    "spam",
    "sausage",
    "shrimp",
    "tofu",
    "mushroom",
    "spinach",
    "corn",
    "onion",
    "herb",
    "herbs",
    "curry",
    "gochujang",
    "furikake",
    "nori",
    "seaweed",
    "tomato",
    "avocado",
    "chicken",
    "beef",
    "pork",
]

# Words that smuggle in a second upgrade or a second dose without
# naming an ingredient: "plus another spoonful" breaks the single
# upgrade rule just as surely as naming an egg does.
SECOND_UPGRADE_SIGNALS = ["another", "plus", "second", "extra", "also"]

# Vague praise a chef judge discounts. The sentence must show the bowl
# through concrete sight, smell, texture, and taste, never claim in
# the abstract that it is delicious or amazing, so these words are
# banned outright rather than merely discouraged.
VAGUE_PRAISE = [
    "delicious",
    "amazing",
    "incredible",
    "perfect",
    "best",
    "genius",
    "restaurant",
    "ultimate",
    "yummy",
    "tasty",
    "flavorful",
    "flavourful",
    "mouthwatering",
    "mouth-watering",
]

# The narrative arc the judge reads, in order: the action, the single
# upgrade, the packet, the broth it transforms, then sight, smell,
# texture, taste, and the strands the flavor clings to. Scrambling
# this order keeps every sensory word while destroying the vivid
# cause-and-effect the sentence wins on, so the order is vetted too.
ORDERED_TOKENS = [
    "stir",
    "chili",
    "crisp",
    "instant",
    "noodles",
    "broth",
    "glossy",
    "red",
    "fragrant",
    "crunchy",
    "savory",
    "heat",
    "clinging",
    "springy",
    "strand",
]


def fail(reason):
    raise ValueError("vetting failed: " + reason)


def vet(text):
    # Gate shape: UTF-8 text of 1 to 180 characters, not only whitespace.
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail("length " + str(len(text)) + " outside 1-180 characters")
    if text.strip() == "":
        fail("entry is only whitespace")
    if text != text.strip():
        fail("edge space present")
    if "  " in text:
        fail("double space present")

    # Exactly one sentence: one full stop, at the very end, and no other
    # sentence-ending punctuation anywhere.
    if not text.endswith("."):
        fail("sentence must end with a full stop")
    if text.count(".") != 1:
        fail("expected exactly one full stop, found " + str(text.count(".")))
    for mark in ["!", "?"]:
        if mark in text:
            fail("unexpected sentence punctuation: " + mark)

    # No clause-smuggling punctuation either. A semicolon, colon,
    # parenthesis, bracket, or slash could bolt a second clause or a
    # list of extra ingredients onto the sentence while keeping it
    # technically one sentence, so the entry stays a single flowing
    # clause joined only by its one comma.
    for mark in [";", ":", "(", ")", "[", "]", "/"]:
        if mark in text:
            fail("clause punctuation not allowed: " + mark)
    if text.count(",") != 1:
        fail("expected exactly one comma, found " + str(text.count(",")))

    # No control characters. Checked by code point so the source itself
    # carries no escape sequences that could corrupt the file.
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127:
            fail("control character with code point " + str(code) + " present")

    lowered = text.lower()

    # The subject and the single upgrade must both be named outright.
    if "instant noodles" not in lowered:
        fail("entry must name the instant noodles")
    if "chili crisp" not in lowered:
        fail("entry must name the chili crisp upgrade")
    if "one spoonful" not in lowered:
        fail("entry must state the single spoonful dose")
    if not text.startswith("Stir one spoonful of chili crisp"):
        fail("entry must open with the upgrade action")

    # Word-level checks run on whole tokens, not substrings, so a
    # sensory word hiding inside a longer word cannot fake an anchor
    # and a forbidden name cannot hide inside one either.
    cleaned = lowered
    for mark in [",", ".", ";", ":", "!", "?", "(", ")", "[", "]"]:
        cleaned = cleaned.replace(mark, " ")
    tokens = cleaned.split()

    # Every sensory anchor must survive any future edit.
    for word in SENSORY_WORDS:
        if word not in tokens:
            fail("sensory word missing: " + word)

    # Single-upgrade guard: no second ingredient may join the sentence,
    # and neither may a word that adds a second upgrade or dose.
    for word in FORBIDDEN_INGREDIENTS:
        if word in tokens:
            fail("second upgrade ingredient present: " + word)
    for word in SECOND_UPGRADE_SIGNALS:
        if word in tokens:
            fail("second upgrade signal present: " + word)
    if " and a " in lowered:
        fail("second item introduced by and-a phrasing")

    # Exactly one upgrade, named once, at one dose, on one packet.
    if lowered.count("chili crisp") != 1:
        fail("chili crisp must be named exactly once")
    if lowered.count("instant noodles") != 1:
        fail("instant noodles must be named exactly once")
    if tokens.count("spoonful") != 1:
        fail("exactly one spoonful dose must be stated")

    # No vague praise: concrete sensory detail carries the sentence.
    for word in VAGUE_PRAISE:
        if word in tokens:
            fail("vague praise word present: " + word)

    # The narrative arc must stay in order: action, upgrade, packet,
    # broth, sight, smell, texture, taste, clinging strands.
    positions = []
    for word in ORDERED_TOKENS:
        if word not in tokens:
            fail("ordered anchor missing: " + word)
        positions.append(tokens.index(word))
    for index in range(len(positions) - 1):
        if positions[index] >= positions[index + 1]:
            fail(
                "sensory order broken at "
                + ORDERED_TOKENS[index]
                + " before "
                + ORDERED_TOKENS[index + 1]
            )

    # Density guard: the sentence should stay a full, concrete mouthful
    # of detail rather than shrinking into vague praise, while keeping
    # clear of the character cap.
    words = text.split(" ")
    if len(words) < 24:
        fail("sentence too thin at " + str(len(words)) + " words")
    if len(text) < 150:
        fail("sentence too short to carry the sensory detail")


def main():
    vet(ENTRY)

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        out_dir = os.path.abspath(configured)
    else:
        out_dir = "/output"

    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    # Write exactly the sentence plus a final newline, UTF-8.
    payload = ENTRY + chr(10)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(payload)

    print("entry.txt written to " + target)
    print("characters: " + str(len(ENTRY)) + " (plus final newline)")
    print("words: " + str(len(ENTRY.split(" "))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
