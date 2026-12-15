#!/usr/bin/env python3
"""Round-two entry for Name a Tiny Holiday for Today.

The brief asks for one invented holiday: a memorable name plus a
one-line celebration, the whole thing inside 140 characters. Charm
and originality matter most, then a ritual anyone could actually
perform today, with no filler words.

Round one scored in the top slice with a census of a mundane pocket,
so this round keeps that census energy but moves it to a new stage:
the fridge door, where the counted residents get elected to office.

Three original candidates drafted in this session:
1. CHOSEN: "Fridge-Door Census Day: count every magnet, elect the
   crookedest mayor, and let it hold tonight's shopping list."
   Counting magnets is a two-minute ritual, the crookedest one
   winning an election is the surprising twist, and the mayor then
   does a real job tonight instead of just being admired.
2. REJECTED: "Kitchen-Spoon Census Day: line up every spoon, crown
   the most bent one, and let the new monarch stir your next
   drink." Visual and doable, but crowning bent cutlery is a shape
   other tiny-holiday entries reach for often.
3. REJECTED: "Stairwell Echo Day: whisper today's smallest worry
   to the third step, then answer it kindly in your best announcer
   voice." Warm, yet it needs a stairwell, so fewer people could
   celebrate it today than could open a fridge door.

Deterministic and offline: the program always emits the same single
line, checks it against the brief, and stores it in entry.txt under
MAKEFUN_OUTPUT_DIR (or the current directory when that is unset).
"""

import hashlib
import os
import sys

LIMIT = 140
HOLIDAY = "Fridge-Door Census Day"
RITUAL = (
    "count every magnet, elect the crookedest mayor, "
    "and let it hold tonight's shopping list"
)
# Pinned after the first local run; a drift here means the entry
# text changed without anyone re-checking it against the brief.
EXPECTED_CHARS = 112
EXPECTED_SHA256 = (
    "895a607a62ee1cef0b2e6c5a225c1c3b471f9e95b43f04fcea34c7a2554606de"
)


def compose():
    """Join the holiday name and its ritual into one sentence."""
    return HOLIDAY + ": " + RITUAL + "."


def validate(text):
    """Raise ValueError unless text fits the published brief."""
    if text.count("\n") or text.count("\r"):
        raise ValueError("the holiday must fit on one line")
    if len(text) > LIMIT:
        raise ValueError(
            "%d characters exceeds the %d limit" % (len(text), LIMIT)
        )
    name, colon, ritual = text.partition(": ")
    if not colon or not name.endswith("Day"):
        raise ValueError("open with the holiday name, then a colon")
    if ritual.count(".") != 1 or not ritual.endswith("."):
        raise ValueError("the celebration is exactly one sentence")
    # Three concrete beats carry the joke: a countable census, an
    # election with a flawed winner, and a job for the winner.
    for beat in ("count every magnet", "crookedest mayor",
                 "shopping list"):
        if beat not in ritual:
            raise ValueError("missing ritual beat: " + beat)
    # Shapes that crowd this field (socks, houseplants, browser
    # tabs, generic appreciation) would blur the entry into noise.
    lowered = text.lower()
    for crowded in ("sock", "houseplant", "browser tab",
                    "appreciation", "national"):
        if crowded in lowered:
            raise ValueError("crowded shape used: " + crowded)
    return text


def emit(text):
    """Write the entry, then read it back and compare digests."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    target = os.path.join(folder, "entry.txt")
    payload = (text + "\n").encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise ValueError("entry.txt did not read back intact")
    digest = hashlib.sha256(payload).hexdigest()
    if len(text) != EXPECTED_CHARS:
        raise ValueError("character count drifted from the pin")
    if digest != EXPECTED_SHA256:
        raise ValueError("entry digest drifted from the pin")
    return target, digest


def main():
    text = validate(compose())
    target, digest = emit(text)
    print(text)
    print("length %d of %d" % (len(text), LIMIT))
    print("wrote %s sha256 %s" % (target, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
