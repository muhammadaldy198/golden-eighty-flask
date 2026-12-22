# SPDX-License-Identifier: MIT
import os

# Golden Eighty Decigram: 80g, 14.4g fragrance + 65.6g alcohol.
# Vanilla heaviest 2.5g, bergamot smallest 0.1g. Checkpoints 6.0/12.5/14.4.
RECIPE = (
    "Golden Eighty Decigram, a J'adore-inspired perfume for one "
    "80g bottle, cosmetic-grade oils only, never food extracts. "
    "Weigh on a 0.1g scale into 65.6g perfumer's alcohol, base "
    "first: vanilla 2.5g, musk 1.7g, cedar 1.1g, blackberry 0.7g; "
    "scale checkpoint 6.0g, reweigh if it misses. Heart next: "
    "jasmine 1.8g, rose 1.5g, lily-of-the-valley 0.9g, tuberose "
    "0.6g, freesia 0.6g, plum 0.5g, orchid 0.4g, violet 0.2g; "
    "checkpoint 12.5g. Top last: pear 0.7g, magnolia 0.4g, melon "
    "0.3g, peach 0.2g, mandarin 0.2g, bergamot 0.1g, smallest "
    "because it shouts; checkpoint 14.4g fragrance. If any "
    "supplier IFRA limit is lower, cut that note to the limit and "
    "top up with alcohol. Cap, shake daily the first week, cure "
    "cool and dark 28 days; paper-test day 7 and 21, pear first, "
    "jasmine-rose heart, vanilla-musk trail. Patch test one spray "
    "on your inner forearm, wait 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
