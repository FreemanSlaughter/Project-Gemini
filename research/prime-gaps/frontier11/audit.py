"""Replay the published maximal-gap sequence and the 10^20 to 1.47 x 10^20 frontier.
Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
from argparse import ArgumentParser
from pathlib import Path
from hashlib import sha256
from csv import reader
import re

HERE = Path(__file__).resolve().parent
UNIT = 10**15
SURVEY = "73b0162feb8474814a931979e1bf4ee7dc553c900d70add0d48f0a6e52027cbb"
OEIS = "9e4d829fc00101ea7b7776837f2f9063fd898ce0ea28c5aebecba4c27a7cc090"
LIMIT = 318665857834031151167461
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def prime(n):
    """Strong probable-prime tests to the first twelve prime bases, within their proven range."""
    if not 0 <= n < LIMIT:
        raise ValueError(f"{n} outside deterministic range")
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for p in BASES:
        x = pow(p, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(1, s):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def check_pair(lo, gap):
    assert gap > 0 and prime(lo) and prime(lo + gap), (lo, gap)
    for n in range(lo + 1, lo + gap):
        assert not prime(n), (lo, gap, n)


def extract(sheet):
    """Preserve public numerical findings and status, omitting volunteer details and duplicate summaries."""
    assert sha256(sheet.read_bytes()).hexdigest() == SURVEY, "Different sheet snapshot"
    with sheet.open(newline='') as f:
        itr = reader(f)
        assert next(itr)[:3] == ['Start *1e15', 'End *1e15', 'Status']
        yield 'start_e15\tend_e15\tstatus\tgap\tstarts'
        for row in itr:
            a, b, status = row[:3]
            assert status in ('Complete', 'Reserved', 'Open')
            starts = ','.join(x for x in row[6:9] if x)
            yield '\t'.join([a, b, status, row[5] or '-', starts or '-'])


def ledger(data):
    a = data.read_bytes()
    assert sha256(a).hexdigest() == OEIS, "Different OEIS snapshot"
    return [tuple(map(int, line.split())) for line in a.splitlines() if line.strip()]


def maxima(sql):
    record = re.compile(r"INSERT INTO gaps VALUES\((\d+),1,'C','F','C','[^']+',-?\d+,[^,]+,[^,]+,'(\d+)'\);")
    for line in sql.open():
        if re.match(r'INSERT INTO gaps VALUES\(\d+,1,', line):
            gap, start = map(int, record.fullmatch(line.strip()).groups())
            yield start, gap


def audit(sql, file):
    observed = []
    prev = 0
    history = list(maxima(sql))
    for i, (lo, gap) in enumerate(history, 1):
        assert lo > prev
        prev = lo
        check_pair(lo, gap)
        observed.append((i, gap))
    assert len(observed) == 85 and observed[-1] == (85, 1854)
    assert all(x[1] < y[1] for x, y in zip(observed, observed[1:]))
    if file:
        assert observed == ledger(file)
    else:
        # b005250.txt as served by OEIS uses LF and a final newline.
        raw = ''.join(f'{i} {g}\n' for i, g in observed).encode()
        assert sha256(raw).hexdigest() == OEIS
    print('Prime Gap List maxima matched OEIS A005250', len(observed))
    pairs = []
    with (HERE / 'blocks.tsv').open() as f:
        rows = reader(f, delimiter='\t')
        assert next(rows) == ['start_e15', 'end_e15', 'status', 'gap', 'starts']
        for i, (a, b, status, value, starts) in enumerate(rows):
            assert (int(a), int(b)) == (100000 + i * 100, 100100 + i * 100)
            assert status == ('Complete' if i < 470 else 'Reserved' if i < 500 else 'Open')
            if status != 'Complete':
                assert value == starts == '-'
                continue
            for start in starts.split(','):
                p, g = int(start), int(value)
                assert int(a) * UNIT <= p < int(b) * UNIT
                check_pair(p, g)
                pairs.append((p, g))
        assert i == 999
    assert len(pairs) == len(set(pairs)) == 481
    old = max(g for p, g in history if p < 10**20)
    added = []
    for p, g in sorted(pairs):
        if g > old:
            added.append((p, g))
            old = g
    assert added == [(p, g) for p, g in history if p >= 10**20]
    assert added == [(101412319996363309069, 1854)]
    print('Blocks marked complete', 470)
    print('Reported pairs including ties', len(pairs))
    print('Distinct pairs checked including earlier maxima', len(set(pairs + history)))
    p0 = added[-1][0]
    print('Record lower prime, gap, upper prime', p0, old, p0 + old)
    print('Published completed frontier', 147000 * UNIT)
    print('First block marked open', 150000 * UNIT)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--sql', type=Path, default=HERE.parent / 'records/allgaps.sql')
    parser.add_argument('--extract', type=Path, help='Normalize the exact public CSV to stdout')
    parser.add_argument('--oeis', type=Path, help='Compare directly with archived b005250.txt')
    args = parser.parse_args()
    if args.extract:
        print(*extract(args.extract), sep='\n')
    else:
        audit(args.sql, args.oeis)
