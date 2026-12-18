"""Replay the 37 size-four quotient pools. Python 3.10+, no dependencies."""
from pathlib import Path
from math import isqrt
from itertools import combinations
import json
def check(t):
    if not t:raise ValueError('invalid quotient certificate')
def prime(p):return p>=2 and all(p%j for j in range(2,isqrt(p)+1))
def replay(rows):
    small=[p for p in range(3,29) if prime(p)]
    pairs=list(combinations(small+[29],2))+[(29,31)]
    check(len(rows)==len(pairs)==37)
    out={}
    for p,q in pairs:
        t=rows[f'{p}_{q}']
        n=len(t);den=(p-1)*(q-1)
        check(0<=t[0]<=t[-1]<=1440 and t==sorted(set(t)))
        check(all(x%2==0 for x in t))
        check((n-1)*den<=196*p*q<n*den)
        for r in range(3,n+1,2):
            if prime(r) and not (r<29 and r in (p,q)):
                check(len({x%r for x in t})<r)
        out.update({f'{key}_{p}_{q}':dict(num=v,den=1) for key,v in
                    dict(n=n,D=t[-1]-t[0],green=n*den-196*p*q,red=(n-1)*den-196*p*q).items()})
    check(max(x[-1]-x[0] for x in rows.values())==1440)
    return out
if __name__=='__main__':
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(replay(doc['rows'])==doc['rationals'])
    print('all 37 quotient pools passed, with 37 failing one-entry deletions')
