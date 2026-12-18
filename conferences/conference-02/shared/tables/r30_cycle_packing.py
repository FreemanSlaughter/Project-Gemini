"""All marked restrictions of a 4+3+2 packing. Run with python3 -I."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import json, sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

def rat(q):
    return dict(num=q.numerator, den=q.denominator)

def cycles(sigma):
    pool=set(range(len(sigma)))
    out=[]
    while pool:
        x=min(pool)
        c=[]
        while x in pool:
            pool.remove(x)
            c.append(x)
            x=sigma[x]
        assert c[0]==x
        out.append(tuple(c))
    return out

groups=(4,3,2)
n=sum(groups)
g=len(groups)
b=Q(1,31)
rho=Q(1,6)
assert n*b<g*(rho-b) and max(groups)*b<rho
indices=[range(0,4),range(4,7),range(7,9)]
scores=Counter()
terms=perms=0
for chunks in product(*(permutations(I) for I in indices)):
    perm=sum(chunks,())
    perms+=1
    cs=cycles(perm)
    for bits in product((0,1),repeat=len(cs)):
        marked={x for c,bit in zip(cs,bits) if bit for x in c}
        key=tuple(y if x in marked else -1 for x,y in enumerate(perm))
        r=sum(1 for c,bit in zip(cs,bits) if not bit and (len(c)>1 or '--red' not in sys.argv))
        scores[key]+=(-1)**r
        terms+=1

hist=Counter()
for key,score in scores.items():
    u=tuple(sum(key[x]<0 for x in I) for I in indices)
    k=sum(u)
    expected=(-1)**k if max(u)<=1 else 0
    assert score==expected,('unmarked cycle sign',u,score,expected)
    if k*b>g*b or ('--red-boundary' in sys.argv and k*b==g*b):
        assert score==0,('strict mass threshold required',u,score)
    hist[k,score]+=1
assert (perms,terms,len(scores))==(288,17280,5200)
assert hist[g,-1]==288 and hist[0,1]==288
assert sum(hist[k,j] for k,j in hist if j)==2304
doc=dict(groups=groups,weight=rat(b),cutoff=rat(rho),mass_bound=rat(g*b),
         permutations=perms,terms=terms,marked_families=len(scores),
         histogram=[dict(unmarked=k,sign=rat(Q(j)),count=v) for (k,j),v in sorted(hist.items())])
dst=Path(__file__).with_suffix('.json')
doc['groups']=list(groups)
if '--write' in sys.argv:dst.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(dst.read_text())==doc
print('PASS',perms,terms,len(scores),hist)
