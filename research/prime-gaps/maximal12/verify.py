"""Check the manifest, coordinates, overlaps, counts and all saved gap proofs."""
from collections import Counter
import re, json
from decimal import Decimal
from search import BASE, WIDTH, HERE, ROOT, STRIDE, THRESHOLD, jobs
from recover import rows, check
from joins import boundaries, prime, check_pair, COUNT

def verify():
    cuts = list(boundaries())
    assert [tuple(map(int, r.values())) for r in rows(HERE/'joins.tsv')] == cuts
    prior = rows(ROOT/'maximal11/scans.tsv')[-1]
    assert int(prior['high']) == BASE and int(prior['last']) == cuts[0][3]
    gaps = rows(HERE/'gaps.tsv')
    needed = set()
    by_block = Counter()
    maxima = Counter()
    prev = BASE-1
    for g in gaps:
        i, offset, p, q, length, left, right = map(int, g.values())
        assert 0 <= i < COUNT and prev < p < q and q-p == length >= 900
        assert left%2 == right%2 == 0 and 0 < left <= THRESHOLD-510
        assert THRESHOLD-left < length <= right <= THRESHOLD
        assert cuts[i][2] <= p-left and p+right <= cuts[i+1][3]
        assert prime(p-left) and prime(p+right)
        check_pair(p, length)
        path = HERE/'proofs'/f'{p}.json'
        assert check(json.loads(path.read_text())) == (p, q)
        needed.add(path)
        prev = q-1
        by_block[i] += 1
        maxima[i] = max(maxima[i], length)
    assert set((HERE/'proofs').glob('*.json')) == needed
    scans = rows(HERE/'scans.tsv')
    extra = rows(HERE/'shortfalls.tsv')
    times = rows(HERE/'times.tsv')
    totals = Counter()
    speed = Counter()
    digests = set()
    prior_high = BASE
    for plan, r, s, t in zip(jobs(0, COUNT-1), scans, extra, times, strict=True):
        i, lo, hi = plan
        assert int(s['block']) == int(t['block']) == int(r['block']) == i
        assert (int(r['low']), int(r['high']), int(r['threshold'])) == (lo, hi, THRESHOLD)
        assert lo == prior_high and hi-lo == WIDTH
        prior_high = hi
        p, q = int(r['first']), int(r['last'])
        assert (p, q) == (cuts[i][2], cuts[i+1][3]) and p < lo < hi < q
        assert int(r['excess']) == 0, 'Verify a possible record before giving a negative result'
        n, size, screens = int(r['links']), int(r['bytes']), int(r['screens'])
        assert 2*n <= q-p <= THRESHOLD*n and n <= size <= 3*n and screens > 0
        sha = r['sha256']
        assert re.fullmatch('[0-9a-f]{64}', sha) and sha not in digests
        digests.add(sha)
        k = int(sha[:16], 16) % STRIDE
        count = (n + STRIDE-1-k)//STRIDE + int((n-1)%STRIDE != k)
        assert int(r['examined']) == count
        escapes, internal, found, best = [int(s[a]) for a in ('escapes','internal','found','largest')]
        assert size == n+2*escapes and 0 <= found == by_block[i] <= internal <= escapes
        assert best%2 == 0 and (best >= 512 if internal else best == 0)
        assert (best == maxima[i]) if found else (best < 900)
        totals.update(links=n, screens=screens, checked=count, size=size, escapes=escapes, internal=internal)
        name = 'base' if i<20 else 'vec-dual-strong-lazy'
        assert t['method'] == name and Decimal(t['cpu']) > 0
        speed[name] += Decimal(t['cpu'])
    assert prior_high == BASE + 20*10**12
    for r in rows(ROOT/'fast12/long.tsv'):
        assert all(r[x] == scans[0][x] for x in ('first','last','links','excess','sha256'))
        assert r['tests'] == scans[0]['screens'] and int(r['bound']) == THRESHOLD
    assert rows(HERE/'holdout.tsv') == [scans[100]]
    print('New half-open interval', BASE, prior_high)
    print('Width, blocks, boundary pairs', prior_high-BASE, len(scans), len(cuts))
    print('Maximum gap crossing a block cut', max(c[4] for c in cuts))
    print('Steps, candidate screens, encoded bytes, GMP right endpoint checks',
          *(totals[k] for k in ('links','screens','size','checked')))
    for name, cpu in speed.items():
        print('Scanner CPU seconds', name, cpu)
    print('Escaped steps, internal retreats, consecutive gaps at least 900 recovered',
          totals['escapes'], totals['internal'], len(gaps))
    for g in gaps:
        if int(g['gap']) == max(maxima.values()):
            print('Largest recovered example', g['lower'], g['upper'], g['gap'])
    print('No consecutive gap exceeding', THRESHOLD, 'between', cuts[0][2], 'and', cuts[-1][3])
    print('Combined width including previous run', prior_high-147000000000000000000)

if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions')
    verify()
