"""Exact grouped cycle tests for r28_chorus_sentinel.md. Python standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import json, sys
if not __debug__:
    raise RuntimeError("assertions required")

def parts(items):
    if not items:
        yield ()
        return
    x, *rest = items
    for p in parts(rest):
        yield (x,) + p
        for i, block in enumerate(p):
            yield p[:i] + (block | x,) + p[i+1:]

def merged(groups):
    for blocks in product(*(parts(g) for g in groups)):
        yield tuple(sorted(sum(blocks, ())))

def weight(p):
    return prod(factorial(b.bit_count()-1) for b in p)

def test(N, groups, sentinel, n):
    # Symbolic coefficients in sum(1-a), labelled by marked blocks, j and buffer bit.
    lengths=[]; with_s=[]; plain=[]
    for group in groups:
        indices=tuple(1<<(len(lengths)+i) for i in range(len(group)+1))
        lengths.extend((*group,sentinel))
        with_s.append(indices)
        plain.append(indices[:-1])
    rem=N-sum(lengths)-n
    assert rem>0 and N%2
    def mass(x):
        return sum(l for i,l in enumerate(lengths) if (x>>i)&1)
    raw=Counter(); target=Counter()
    signed=Counter()
    for p in merged(with_s):
        w=weight(p)*(-1)**(n+len(p))
        for choice in product((0,1),repeat=len(p)):
            m=tuple(b for b,i in zip(p,choice) if i)
            signed[m]+=w
    for m,w in signed.items():
        if not w:continue
        for f in (0,1):
            stop=min(n,N//2-mass(sum(m))-f*rem)
            for j in range(stop+1):
                raw[m,j,f]+=w*comb(n,j)*(-2)**(len(m)+j+f)
    d=N//2-sum(map(sum,groups))
    for p in merged(plain):
        for j in range(min(d,n)+1):
            target[p,j,0]=(-1)**(n+len(groups))*weight(p)*2**len(p)*comb(n,j)*(-2)**j
    diff=[(k,raw[k]-target[k]) for k in raw.keys()|target.keys() if raw[k]!=target[k]]
    assert not diff, ("extra or missing marked coefficients",len(diff),min(diff))
    return dict(n=n,buffer=rem,terms=len(target),l1=sum(map(abs,target.values())))

def rat(q):
    return dict(num=q.numerator,den=q.denominator)

N=401
examples=[((31,34),(30,35),(33,32)),((21,22,22),(31,34),(33,32))]
out=[]
for groups in examples:
    b=42
    if "--red" in sys.argv:b=40
    ns=[0,1,9,25,49,74]
    if "--red-buffer" in sys.argv:ns.append(75)
    out.append(dict(N=N,groups=list(map(list,groups)),sentinel=b,
        slack=rat(Q(1,2)-Q(sum(map(sum,groups)),N)),
        gap=rat(Q(b-max(map(max,groups)),N)),
        tests=[test(N,groups,b,n) for n in ns]))
path=Path(__file__).with_suffix('.json')
doc=dict(scope="Symbolic tests of exact-half sentinel cancellation",examples=out)
if "--make" in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',sum(len(x['tests']) for x in out),'instances')
