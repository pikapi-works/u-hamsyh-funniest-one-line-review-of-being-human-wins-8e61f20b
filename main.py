"""Product review of being human, one sentence, stars at the end.

Craft notes: the brief puts funniness first, then the single sentence
closing with a star rating, then a fresh angle, then economy \u2014 25
words or fewer. I framed the human experience as a shipped product
with downloadable content, because that lets three everyday complaints
behave like feature reviews: sleep is a broken DLC, back pain is an
unlock at level 30, and the missing manual explains the whole user
base. Two stars, not one: the graphics and snacks genuinely earn
something, and a fair review is funnier than a rant. Word count is
checked in the build notes; the sentence closes on the rating exactly
as required. Deterministic output.
"""
import os

# Revision pass: 21 words including the rating token, so the line keeps
# four words of headroom under the 25-word cap however it is counted.
# Finisher check: opening on praise ("graphics and snacks") before the
# complaints is what makes the two stars feel earned rather than stingy.
ENTRY = (
    "Great graphics and snacks, but the sleep DLC is broken, back pain "
    "unlocks at 30, and nobody read the manual: \u2605\u2605\u2606\u2606\u2606"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
