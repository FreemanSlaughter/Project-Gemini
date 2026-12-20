"""Export compact chain excerpts, then recheck every prime and step with Python integers."""
import csv, sys, hashlib, argparse
from pathlib import Path
from search import THRESHOLD, HERE
from joins import prime, check_pair
from recover import rows

LENGTH = 128

def decode(data):
    pos = 0
    while pos < len(data):
        code = data[pos]
        pos += 1
        if code == 255:
            assert pos+2 <= len(data)
            g = int.from_bytes(data[pos:pos+2], 'big')
            assert g < THRESHOLD-508
            pos += 2
        else:
            g = THRESHOLD - 2*code
        assert 0 < g <= THRESHOLD and g % 2 == 0
        yield g

def extract(data, middle, p, before, after):
    # Every escape encodes an even step below 1,346. Neither of its
    # two payload bytes can be 255, so the encoding decodes backward too.
    lo = hi = middle
    for _ in range(before):
        assert lo > 0
        lo -= 3 if lo >= 3 and data[lo-3] == 255 else 1
    for _ in range(after):
        hi += 3 if data[hi] == 255 else 1
    assert 0 <= lo <= middle <= hi <= len(data)
    return lo, p-sum(decode(data[lo:middle])), p+sum(decode(data[middle:hi])), data[lo:hi].hex()

def windows(scan, gaps):
    yield 'start', 0, int(scan['first']), 0, LENGTH
    for g in gaps:
        if g['block'] == scan['block']:
            yield 'gap', int(g['byte_offset']), int(g['lower']), LENGTH//2, LENGTH//2
    yield 'end', int(scan['bytes']), int(scan['last']), LENGTH, 0

def generate(work):
    gaps = rows(HERE/'gaps.tsv')
    emit = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n').writerow
    emit('block kind offset first last chain_hex'.split())
    for r in rows(HERE/'scans.tsv'):
        i = int(r['block'])
        raw = (work/f'{i:04d}.bin').read_bytes()
        assert hashlib.sha256(raw).hexdigest() == r['sha256'] and len(raw) == int(r['bytes'])
        for kind, *spec in windows(r, gaps):
            emit([i, kind, *extract(raw, *spec)])

def verify():
    gaps = rows(HERE/'gaps.tsv')
    pairs = {int(g['lower']):g for g in gaps}
    data = iter(rows(HERE/'samples.tsv'))
    count = hits = 0
    for scan in rows(HERE/'scans.tsv'):
        for kind, offset, p, before, after in windows(scan, gaps):
            r = next(data)
            assert (r['block'], r['kind']) == (scan['block'], kind)
            raw = bytes.fromhex(r['chain_hex'])
            steps = list(decode(raw))
            assert len(steps) == before+after == LENGTH
            begin = int(r['offset'])
            assert 0 <= begin and begin+len(raw) <= int(scan['bytes'])
            assert offset == begin+sum(1 if g >= THRESHOLD-508 else 3 for g in steps[:before])
            x = int(r['first'])
            assert p == x+sum(steps[:before]) and prime(x)
            for step in steps:
                x += step
                assert prime(x)
            assert int(scan['first']) <= int(r['first']) < x == int(r['last']) <= int(scan['last'])
            if kind == 'gap':
                g = pairs[p]
                assert (steps[before-1], steps[before]) == (int(g['step_before']), int(g['step_after']))
                check_pair(p, int(g['gap']))
                hits += 1
            count += 1
    assert next(data, None) is None and hits == len(gaps)
    print('Windows, links, prime checks including repeated anchors, gaps', count, count*LENGTH, count*(LENGTH+1), hits)

if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions')
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--generate', type=Path)
    a = cli.parse_args()
    if a.generate: generate(a.generate)
    else: verify()
