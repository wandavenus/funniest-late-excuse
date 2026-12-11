"""Funniest One-Line Excuse for Being Late. Gate: one line, 1-200
characters. The judge rewards a real laugh, an unexpected turn away from
the obvious traffic/alarm/cat routes, tight wording, and a line worth
repeating to a friend. This entry must differ from the sibling excuse
quest, so no toddlers, keys or shoes here.

Candidates drafted for this entry:
1. Sorry I am late: I waved back at someone who was not waving at me and
   had to move house emotionally before I could leave.
2. I was on my way when my reflection looked tired, so I stopped to give
   us both a pep talk.
3. My calendar said leave now, my couch said one episode, and the couch
   had home-field advantage.
4. Sorry, I got into a staring contest with my front door because I could
   not remember locking it, and the door won.
5. I left early, saw my bus across the street, waved at the driver, and
   he waved back as he drove away.
6. I tried to leave three times, remembered a different charger each time,
   and by the third I no longer believed in myself.
7. My houseplant looked at me like that again, so I watered it, apologised,
   and somehow we are both still disappointed.

Pick: candidate 5. It sets up diligence (left early), then the friendly
wave back from the departing driver turns politeness into the whole
disaster. Short, visual, and the easiest of the seven to retell.
"""

import os

ENTRY = (
    "Sorry I'm late: I left early, saw my bus across the street, waved "
    "at the driver, and he waved back as he drove away."
)


def main() -> None:
    # Gate guard: one line only, at most 200 characters.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
