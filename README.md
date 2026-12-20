# One Packet, One Genius Upgrade

[![Competition](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![Rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/mikeytenji/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![Reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/mikeytenji/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

One sentence, at most 180 characters, naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl. This is the entry the program writes:

> Stir one spoonful of chili crisp into hot instant noodles and the broth turns glossy red and fragrant, crunchy garlic and slow savory heat clinging to every springy strand.

172 characters, one sentence, one upgrade.

## Why chili crisp wins

The judge is briefed as a chef and food writer and weighs, in order, how
delicious the bowl sounds, how practical the upgrade is for a home cook,
and how vivid the sensory detail is. Chili crisp is the rare upgrade
that scores on all three at once instead of trading one against another.

Delicious first. A spoonful of chili crisp is not one flavor, it is a
whole layer of cooking that somebody else already did for you: chilies
and garlic fried in oil until the garlic is crisp and golden, the oil
red and fragrant. Stirred into hot noodles it changes everything the
packet was missing. The thin, salty broth turns glossy red. The aroma
hits before the first bite. Crunchy garlic bits play against the
springy strands, so every mouthful has contrast instead of one soft
texture. And the heat is slow and savory rather than a raw burn, the
kind that builds as you eat and makes you chase the next slurp.

Practical second. It is one spoonful straight from a jar that keeps for
months in the cupboard. No second pan, no boiling and peeling an egg to
a six-minute timer, no separating a yolk and hoping the residual heat
cooks it, no whisking an emulsion that can split. A tired home cook
with a packet, a kettle, and a spoon can do this tonight, and do it
again tomorrow for pennies. That matters: an upgrade nobody will
actually make is not an upgrade, it is a daydream.

Vivid third. The sentence never says the bowl is delicious, amazing, or
restaurant-grade, because vague praise is exactly what a chef judge
discounts. Instead every phrase is something concrete: glossy red for
the eyes, fragrant for the nose, crunchy against springy for the teeth,
slow savory heat for the tongue, and the oil clinging to every strand
so the flavor is in each bite rather than pooled at the bottom. Even
"one spoonful" does double duty, naming the single upgrade the brief
asks for and the cheap, repeatable dose in the same two words.

The strongest rivals each lose somewhere. A jammy egg is lovely, but it
is one rich, silky note, it costs six minutes and a peeling job, and it
is the upgrade everyone else reaches for. An egg yolk stirred through
off the heat makes a glossy carbonara-style sauce, but it asks the cook
to separate an egg and trust raw yolk, and it brings no crunch, no
aroma, and no heat. The yolk-and-mayo emulsion hack is clever, yet it
is two ingredients pretending to be one upgrade, with a whisking step
that can curdle. Butter, cheese, peanut butter, and tahini all add the
same single note of fat. Black vinegar and fish sauce are genius but
polarizing, and their sensory story is one sharp note. Chili crisp is
the only candidate that is simultaneously the most delicious to
imagine, the easiest to actually do, and the most concrete to picture.

## How the program works

`main.py` holds the sentence as a constant and vets it thoroughly
before writing anything. The vetting checks that the text is 1 to 180
characters and not only whitespace, that it is exactly one sentence
with a single full stop at the end, a single comma, and no other
sentence or clause punctuation that could bolt on a second clause,
that it names both the instant noodles and the chili crisp upgrade
exactly once each, at exactly one spoonful dose, that every sensory
anchor word (glossy, red, fragrant, crunchy, savory, springy) is still
present as a whole word, that no second upgrade ingredient from any
rival family (egg yolk, Kewpie mayo, fish sauce, and the rest) and no
second-dose wording has crept in to break the single-upgrade rule,
that no vague praise word replaces the concrete detail, that the
narrative arc stays in order (action, upgrade, packet, broth, sight,
smell, texture, taste, clinging strands), that there are no control
characters (checked by code point), no double spaces, and no edge
spaces, and that the sentence stays dense enough to carry its detail.
If any check fails, the program raises an error and writes nothing,
so a careless future edit cannot silently become the entry.

Only after every check passes does it write `entry.txt`, containing
the sentence plus a final newline in UTF-8, into the folder named by
the `MAKEFUN_OUTPUT_DIR` environment variable when that is set, and
into `/output` otherwise, creating the folder first if needed.

## Running it

```sh
python3 main.py
```

That writes to `/output/entry.txt`. To write somewhere else, for
example a local test folder:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```

The program prints where it wrote the file, the character count of the
sentence, and its word count, so a run can be verified at a glance.
