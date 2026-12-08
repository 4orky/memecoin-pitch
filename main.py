"""Selector for a one-sentence memecoin pitch that does not exist yet.
The contest asks for an invented coin whose name alone raises a grin,
followed by a single deadpan sentence selling it as if it were serious.
Scoring below follows the published priorities in order: mutual need
between name and sentence, instant payoff on first reading, a name that
lingers like a slogan, a believable sales voice carrying a claim, and
an angle that is not the obvious joke. Each contender receives five
grades from zero to five; earlier grades matter more than later ones.
Names spotted in the public entry list were excluded while drafting:
MeetingCoin, SNOOZE, ProcrastinaCoin, $SOCK, $LASTFORK, HOAcoin and
DUSTBUNNY, plus $AUTOCORRUPT, ReceiptCoin, AIRFRYER, GASFEE and also
GRANDMAWALLET, $VOICEMAIL, $KOPI, JAMCOIN, LATER, DividendDad, and
finally LeftOnRead, Proof-of-Silence and DampSockCoin as well.
"""
import hashlib as hashing
import pathlib as paths
import sys as system
CHAR_CAP = 160
PRIORITY = tuple(range(5, 0, -1))
DESTINATION = paths.Path('/output/entry.txt')
EXIT_OK, EXIT_BAD = 0, 1
POOL = (
    ('ToothFairyCoin ($MOLAR) pays you for what you lose in your sleep, no questions asked and no teeth returned.', (5, 5, 5, 5, 5)),
    ('ElevatorCoin ($UP) is the only memecoin contractually guaranteed to go up, because it has never once gone down.', (5, 5, 5, 5, 3)),
    ('BatteryCoin ($LOW) runs on 1% and still outlasts everything in your portfolio.', (5, 5, 5, 4, 4)),
    ('GravityCoin ($FALL) is the only memecoin that promises to go down with dignity, which the whitepaper calls \'controlled descent\'.', (5, 5, 4, 5, 5)),
    ('IglooCoin ($MELT) is the first carbon-negative memecoin, melting at a rate the whitepaper calls \'aggressive deflation\'.', (5, 5, 4, 5, 5)),
    ('FridgeLightCoin ($GLOW) is backed 1:1 by the light that turns on every time you open the fridge at 3 a.m.', (5, 4, 4, 5, 4)),
    ('UmbrellaCoin ($RAIN) goes up when it rains, down when it shines, and stays dry either way.', (5, 4, 4, 4, 5)),
    ('PigeonCoin ($COO) is delivered by actual pigeons, because the blockchain was down.', (4, 5, 5, 3, 5)),
    ('QueueCoin ($LINE) rewards holders for standing in line, because the line is the roadmap.', (5, 4, 4, 4, 4)),
    ('LeafCoin ($LEAF) photosynthesises yield, so your portfolio literally grows in sunlight.', (5, 4, 4, 4, 4)),
    ('SnackCoin ($CRUMB) is the first memecoin you can eat the dip with, literally.', (4, 5, 5, 3, 3)),
    ('MirrorCoin ($ECHO) only mirrors your portfolio, so when you lose money, at least the coin understands.', (4, 4, 4, 3, 4)),
    ('ShowerThoughtCoin ($STEAM) is the only memecoin whose whitepaper was written entirely in the shower, which is, somehow, its best feature.', (4, 4, 3, 3, 4)),
    ('WiFiCoin ($BARS) is the only asset that goes up every time your neighbour changes their password.', (3, 4, 4, 3, 4)))
def weighted_score(grades):
    total = 0
    for position, grade in enumerate(grades):
        total += grade * PRIORITY[position]
    return total
def fits_gate(sentence):
    checks = [sentence.strip() == sentence, 0 < len(sentence) <= CHAR_CAP, chr(10) not in sentence, chr(13) not in sentence]
    return all(checks)
def ranked_pool():
    scored = [(weighted_score(grades), sentence) for sentence, grades in POOL if fits_gate(sentence)]
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored
def tighten_winner(sentence):
    # The draft carries a dead filler clause before its punchline.
    # Dropping 'no questions asked and' lets the promise flow directly
    # into the refusal at the end, which is where the humour sits, so
    # the fairy's no-refund stance arrives in a single clean beat.
    # Splitting on the filler instead of a blind replace also proves
    # the clause was really present: a draft without it passes through
    # untouched rather than silently pretending to have been revised.
    head, filler, tail = sentence.partition('no questions asked and ')
    return head + tail if filler else sentence
def show_pool():
    for score, sentence in ranked_pool():
        print(f'{score:>3} points | {len(sentence):>3} chars | {sentence}')
    return EXIT_OK
def produce_entry():
    if '--list' in system.argv[1:]:
        return show_pool()
    ranking = ranked_pool()
    if len(ranking) < 2:
        print('fewer than two gate-passing contenders', file=system.stderr)
        return EXIT_BAD
    best_score, draft = ranking[0]
    next_score = ranking[1][0]
    if best_score <= next_score:
        print('top score is tied, refusing to choose', file=system.stderr)
        return EXIT_BAD
    final = tighten_winner(draft)
    if not fits_gate(final):
        print('tightened sentence breaches the gate', file=system.stderr)
        return EXIT_BAD
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(final, encoding='utf-8')
    if DESTINATION.read_bytes() != final.encode('utf-8'):
        print('file on disk does not match the chosen sentence', file=system.stderr)
        return EXIT_BAD
    digest = hashing.sha256(final.encode('utf-8')).hexdigest()
    print(f'contenders considered: {len(POOL)}; winning score: {best_score}; length: {len(final)}', file=system.stderr)
    print(f'sha256 => {digest}', file=system.stderr)
    print(final)
    return EXIT_OK
if __name__ == '__main__':
    system.exit(produce_entry())
