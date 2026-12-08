# One-Line Memecoin Pitch, picked by hand and by score.
#
# The brief (make.fun, "One-Line Memecoin Pitch"): invent a memecoin that
# does not exist, give it a name that makes people smile, and pitch it in
# one sentence with a completely straight face. The judge weighs, most
# important first: (1) the name and the pitch need each other -- a pitch
# that would work for any coin loses; (2) the joke lands on the first
# read, name and line paying off together in one beat; (3) the name
# sticks, short and strange enough to repeat the next day, with a
# slogan-like hook; (4) the pitch reads like a real pitch, with a claim,
# a promise or a mock use case delivered straight-faced; (5) the angle is
# fresh, not the obvious first memecoin joke, and not a name already in
# circulation. The gate takes 1 to 160 characters.
#
# First pass: fourteen original lines, each marked 0-5 on those five
# measures in the judge's order, weights 5, 4, 3, 2, 1. The highest
# total wins; the second pass (polish) then revises the winner once.
#
# Names already taken by the field (from the public submissions list,
# avoided here): MeetingCoin, SNOOZE, ProcrastinaCoin, $SOCK, $LASTFORK,
# HOAcoin, DUSTBUNNY, $AUTOCORRUPT, ReceiptCoin, AIRFRYER, GASFEE,
# GRANDMAWALLET, $VOICEMAIL, $KOPI, JAMCOIN, LATER, DividendDad,
# LeftOnRead, Proof-of-Silence, DampSockCoin.
from hashlib import sha256
from sys import argv, stderr, stdout
import os as _os

LIMIT = 160
IMPORTANCE = (5, 4, 3, 2, 1)
OUT = "/output/entry.txt"
SUCCESS = 0
PROBLEM = 1

CANDIDATES = [
    {"line": "ToothFairyCoin ($MOLAR) pays you for what you lose in your sleep, no questions asked and no teeth returned.",
     "marks": (5, 5, 5, 5, 5)},
    {"line": "ElevatorCoin ($UP) is the only memecoin contractually guaranteed to go up, because it has never once gone down.",
     "marks": (5, 5, 5, 5, 3)},
    {"line": "BatteryCoin ($LOW) runs on 1% and still outlasts everything in your portfolio.",
     "marks": (5, 5, 5, 4, 4)},
    {"line": "GravityCoin ($FALL) is the only memecoin that promises to go down with dignity, which the whitepaper calls 'controlled descent'.",
     "marks": (5, 5, 4, 5, 5)},
    {"line": "IglooCoin ($MELT) is the first carbon-negative memecoin, melting at a rate the whitepaper calls 'aggressive deflation'.",
     "marks": (5, 5, 4, 5, 5)},
    {"line": "FridgeLightCoin ($GLOW) is backed 1:1 by the light that turns on every time you open the fridge at 3 a.m.",
     "marks": (5, 4, 4, 5, 4)},
    {"line": "UmbrellaCoin ($RAIN) goes up when it rains, down when it shines, and stays dry either way.",
     "marks": (5, 4, 4, 4, 5)},
    {"line": "PigeonCoin ($COO) is delivered by actual pigeons, because the blockchain was down.",
     "marks": (4, 5, 5, 3, 5)},
    {"line": "QueueCoin ($LINE) rewards holders for standing in line, because the line is the roadmap.",
     "marks": (5, 4, 4, 4, 4)},
    {"line": "LeafCoin ($LEAF) photosynthesises yield, so your portfolio literally grows in sunlight.",
     "marks": (5, 4, 4, 4, 4)},
    {"line": "SnackCoin ($CRUMB) is the first memecoin you can eat the dip with, literally.",
     "marks": (4, 5, 5, 3, 3)},
    {"line": "MirrorCoin ($ECHO) only mirrors your portfolio, so when you lose money, at least the coin understands.",
     "marks": (4, 4, 4, 3, 4)},
    {"line": "ShowerThoughtCoin ($STEAM) is the only memecoin whose whitepaper was written entirely in the shower, which is, somehow, its best feature.",
     "marks": (4, 4, 3, 3, 4)},
    {"line": "WiFiCoin ($BARS) is the only asset that goes up every time your neighbour changes their password.",
     "marks": (3, 4, 4, 3, 4)},
]


def tally(marks):
    return sum(weight * mark for weight, mark in zip(IMPORTANCE, marks))


def eligible(line):
    return (
        line == line.strip()
        and 1 <= len(line) <= LIMIT
        and "\n" not in line
        and "\r" not in line
    )


def front_runner(rows):
    leader = None
    leader_total = -1
    second_total = -1
    for row in rows:
        total = tally(row["marks"]) if eligible(row["line"]) else -1
        if total > leader_total:
            second_total = leader_total
            leader_total = total
            leader = row["line"]
        elif total > second_total:
            second_total = total
    return leader, leader_total, second_total


def polish(line):
    # Second pass, real revision of the winning draft. Weakness of the
    # draft: "no questions asked and no teeth returned" stacks two
    # straight-face policy clauses, and the first is filler -- the joke
    # is entirely in the second. Fix: cut "no questions asked and", so
    # the sentence runs straight from the promise ("pays you for what
    # you lose in your sleep") to the kicker ("no teeth returned") in
    # one beat, and the tooth fairy's no-refunds policy lands harder.
    return line.replace(
        " in your sleep, no questions asked and no teeth returned.",
        " in your sleep, no teeth returned.",
        1,
    )


def run_entry():
    if "--list" in argv:
        for row in CANDIDATES:
            mark = "ok" if eligible(row["line"]) else "over the gate"
            print(f"{tally(row['marks']):3d}  {len(row['line']):3d}  {row['line']}  {mark}")
        return SUCCESS
    draft, points, runner_up = front_runner(CANDIDATES)
    if draft is None:
        stderr.write("no eligible line\n")
        return PROBLEM
    if points <= runner_up:
        stderr.write("pick is not decisive\n")
        return PROBLEM
    entry = polish(draft)
    if not eligible(entry):
        stderr.write("polished line fails the gate\n")
        return PROBLEM
    _os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(entry)
    with open(OUT, "rb") as handle:
        saved = handle.read()
    if saved != entry.encode("utf-8"):
        stderr.write("written bytes differ from the entry\n")
        return PROBLEM
    stderr.write(f"picked from {len(CANDIDATES)} lines, score {points}, {len(entry)} chars\n")
    stderr.write(f"sha256: {sha256(entry.encode('utf-8')).hexdigest()}\n")
    stdout.write(entry + "\n")
    return SUCCESS


if __name__ == "__main__":
    raise SystemExit(run_entry())
