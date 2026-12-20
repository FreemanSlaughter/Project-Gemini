"""Verify each composite cut by finding and checking its two neighboring primes."""
import csv, sys
from search import BASE, WIDTH, ROOT, THRESHOLD
from recover import rows

sys.path.insert(0, str(ROOT/'frontier11'))
from audit import prime, check_pair

COUNT = 200
def boundaries():
    previous = rows(ROOT/'maximal11/joins.tsv')[-1]
    assert previous['start'] == 'end' and int(previous['split']) == BASE
    for i in range(COUNT + 1):
        x = BASE + i*WIDTH
        p, q = x-1, x+1
        while not prime(p):
            p -= 2
        while not prime(q):
            q += 2
        check_pair(p, q-p)
        assert p < x < q and q-p <= THRESHOLD
        if i == 0:
            assert (p, q) == tuple(int(previous[k]) for k in ('prime_at_or_before','prime_at_or_after'))
        yield (i, x, p, q, q-p)

if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions')
    emit = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n').writerow
    emit('cut split prime_before prime_after gap'.split())
    for row in boundaries(): emit(row)
