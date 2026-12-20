#!/usr/bin/env python3
"""One-line excuse for calling in sick.

The program scores a small set of freshly written candidate excuses for
the things a pairwise comedy judge rewards: a clear sick-day opening, one
concrete prop, an escalation that gets worse, and a short punchline at
the end. The winner is gate-checked at 1 to 160 characters on one line
and written to entry.txt in the output directory.
"""
import os
from pathlib import Path

CANDIDATES = [
    "Can't come in today: I sneezed so hard my smartwatch called an "
    "ambulance, and now I have to convince a paramedic it was only pepper.",
    "Sorry, I'm out today: my fever is so high the thermometer just "
    "asked for hazard pay and a day off of its own.",
    "Can't make it in: I coughed on a telehealth call and the doctor's "
    "chatbot has quarantined my entire Wi-Fi network.",
    "Calling in sick: I tried to check my temperature and the "
    "thermometer filed a restraining order against my forehead.",
    "Can't come in: my nose has been running since dawn and it just "
    "sent me a medal ceremony invite for this afternoon.",
]

OPENINGS = ("can't come in", "sorry, i'm out", "can't make it in",
            "calling in sick")
PROPS = ("smartwatch", "thermometer", "chatbot", "nose")
ESCALATIONS = ("ambulance", "hazard pay", "quarantined",
               "restraining order", "medal ceremony")
PUNCHLINES = ("only pepper", "of its own", "wi-fi network",
              "my forehead", "this afternoon")


def score(line):
    """Reward a clear excuse, a concrete prop, escalation and punchline."""
    text = line.lower()
    points = 0
    if text.startswith(OPENINGS):
        points += 3
    points += 2 * sum(prop in text for prop in PROPS)
    points += 3 * sum(word in text for word in ESCALATIONS)
    # A second character who must be convinced in person (a paramedic
    # at the door) turns a claim into a scene, which lands harder
    # than a remote chatbot or an object asking for hazard pay.
    if "convince a" in text:
        points += 3
    points += 4 * sum(text.endswith(word + ".") for word in PUNCHLINES)
    if 90 <= len(line) <= 150:
        points += 2
    if "\n" in line or len(line) > 160:
        points -= 100
    return points


def main():
    # On a tie the shorter line wins: it lands faster and the
    # competition's own tie-break also favours the smaller text.
    winner = max(CANDIDATES, key=lambda line: (score(line), -len(line)))
    assert 1 <= len(winner) <= 160, len(winner)
    assert "\n" not in winner and winner.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner, encoding="utf-8")
    print(winner)
    print(len(winner), "characters")


if __name__ == "__main__":
    main()
