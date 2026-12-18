"""Replay the complete diameter census modulo 21 with Python 3.10+.

The JSON witnesses were discovered with Paper 02 r23_palette.best.
The independent lower test below works on indices in a candidate list.
Compare sets only under translation and reflection mod 21.
"""
import json,sys
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path

units=tuple(x for x in range(21) if gcd(x,21)==1)
primes=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47)
signs={e:tuple(x for x in units if (1 if x%3==1 else -1)*
               (1 if x%7 in (1,2,4) else -1)==e) for e in (1,-1)}

def require(ok):
    if not ok: raise ValueError("failed check")

def key(S):
    # Return normalized residues, orientation, origin.  Original x = a + e*y.
    return min((tuple(sorted(e*(x-a)%21 for x in S)),e,a)
               for e in (1,-1) for a in S)

def classes():
    group={}
    for size in range(1,13):
        for S in combinations(units,size):
            group.setdefault(key(S)[0],[]).append(S)
    return group

def lifted(w,S):
    _,e,a=key(S)
    z=sorted(a+e*x for x in w)
    return [x-21*(z[0]//21) for x in z]

def good(w,S,d):
    return (len(w)==len(set(w))==50 and max(w)-min(w)<=d and
            all(x%21 in S for x in w) and
            all(len({x%p for x in w})<p for p in primes))

def possible(S,d):
    # Pin the least shift to a modulo 21. Every other shift has its parity.
    # Every leaf is an admissible list. At each full prime one class must go.
    def search(live, rows):
        if live.bit_count()<50: return False
        if not rows: return True
        first,*rest=rows
        if any(not (col & live) for col in first):
            return search(live,rest)
        return any(search(live & ~col,rest) for col in first if not (col & 1))

    for a in S:
        points=[a+2*j for j in range(d//2+1) if (a+2*j)%21 in S]
        if len(points)<50: continue
        rows=[]
        for p in primes:
            row=[0]*p
            for j,x in enumerate(points):
                row[x%p] |= 1<<j
            if all(row): rows.append(row)
        rows.sort(key=lambda row: -min(z.bit_count() for z in row))
        if search((1<<len(points))-1,rows):return True
    return False

def verify(data):
    g=classes()
    require(len(data["rows"])==len(g)==1062)
    by_size={s:Counter() for s in range(1,13)}
    focus={}
    for row in data["rows"]:
        c=tuple(row["class"])
        d,w=row["d"],row["w"]
        require(good(w,c,d) and d==max(w)-min(w))
        require(not possible(c,d-1))
        for S in g.pop(c):
            z=lifted(w,S)
            require(good(z,S,d))
            by_size[len(S)][d]+=1
            if len(S)==6 and d>504:
                require(d==510 and len({x%3 for x in S})==1)
            for e,t in signs.items():
                if S==t:
                    require(not good(z,S,d-1))
                    require(not possible(S,d-1))
                    focus[str(e)]=dict(S=list(S),d=d,w=z)
    require(not g and data['signs']==focus)
    require([focus[k]['d'] for k in ('1','-1')]==[484,482])
    require(sum(map(lambda c:sum(c.values()),by_size.values()))==4095)
    require(by_size[6][510]==2 and by_size[6][504]==7)
    require(sum(k for d,k in by_size[6].items() if d<=486)==715)
    for s,h in by_size.items():
        require(data['counts'][str(s)]=={str(x):h[x] for x in h})
        print(s,sum(h.values()),min(h),max(h),h[max(h)])
    print('Verified 4095 sets via 1062 classes, including both sign witnesses.')

if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    if sys.argv[1:]==['--red']:
        # Claim a span two units too short for the positive sign orbit.
        target=key(signs[1])[0]
        row=next(r for r in data['rows'] if tuple(r['class'])==target)
        row['d']-=2
    verify(data)
