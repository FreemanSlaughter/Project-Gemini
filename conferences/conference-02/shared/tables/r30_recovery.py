"""Exact peak cost by slot count. Use --write once, then replay alongside JSON."""
import json
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
import sys

def rat(x):
    q = Fraction(x)
    return dict(num=q.numerator, den=q.denominator)

@lru_cache(None)
def profile(a, rho):
    if not a:
        return {0: 0}
    # Every partition has exactly one block containing the last label.
    out = {}
    def extend(start, used, load):
        rest = tuple(x for i,x in enumerate(a[:-1]) if i not in used)
        for k,c in profile(rest,rho).items():
            price = a[-1]+c
            out[k+1] = min(out.get(k+1,price),price)
        for i in range(start,len(a)-1):
            if load+a[i] >= rho:
                break
            if i>start and a[i]==a[i-1]:
                continue
            extend(i+1,used | {i},load+a[i])
    extend(0,set(),a[-1])
    return out

def test():
    a = (2,)*6+(5,)*2
    p = profile(a,12)
    assert min(p)==2 and p[2]==10 and p[3]==min(p.values())==9
    if '--red' in sys.argv:
        assert p[2]==min(p.values()), 'two slots cannot attain cost nine'
    if '--red-cap' in sys.argv:
        assert profile(a,13)==p, 'admitting load twelve changes the optimum'
    hist = {}
    exceptions = []
    total = 0
    for rho in range(3,13):
        profile.cache_clear()
        for n in range(1,10):
            for v in combinations_with_replacement(range(1,rho),n):
                t = profile(v,rho)
                g = min(t)
                best = min(t.values())
                d = min(k for k in t if t[k]==best)
                assert 2*d <= 3*g, (rho,v,g,d)
                if d>g:
                    exceptions.append(dict(rho=rat(rho),labels=list(map(rat,v)),g=g,d=d,
                                           original=rat(t[g]),optimum=rat(best)))
                total += 1
                key = g,d
                hist[key] = hist.get(key,0)+1
    return dict(strict_capacity=rat(12),labels=list(map(rat,a)),
        price_by_exact_count=[dict(slots=k,price=rat(c)) for k,c in sorted(p.items())],
        ratio=rat(Fraction(3,2)),samples=total,exceptions=exceptions,
        count_by_minimum_and_recovery=[dict(g=g,d=d,lists=n) for (g,d),n in sorted(hist.items())])

if __name__ == '__main__':
    data=test()
    target=Path(__file__).with_suffix('.json')
    raw=json.dumps(data,sort_keys=True,indent=2)+'\n'
    if '--write' in sys.argv:
        target.write_text(raw)
    assert target.read_text()==raw
    print('PASS',data['samples'],'lists')
