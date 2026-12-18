"""Rational row check for the negative eight-part tail. No solver needed."""
import sys,json
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
if not __debug__:raise RuntimeError('assertions required')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from r30_chorus_seven import build,masses
from r24_middle import shapes
def rat(v):return dict(num=v.numerator,den=v.denominator)
dual=json.loads((root/'r30_chorus_eight_dual.json').read_text())
cert={}
for j,(vertices,_,_) in enumerate(shapes(8,15)):
    v=list(map(sum,zip(*vertices)))
    m=masses(v)
    low=[2*x<sum(v) for x in m]
    for w in vertices:
        assert all(15*x<=7*sum(w) if l else 15*x>=8*sum(w) for x,l in zip(masses(w),low))
    def K(w):
        return sum((-1)**i.bit_count()*(2*x-sum(w)) for i,x in enumerate(masses(w)) if low[i])
    if min(map(K,vertices))>=0:continue
    def sym(i):
        return tuple(q for q in range(8) if q==i or all(low[b]==low[b^(1<<i)^(1<<q)]
                    for b in range(256) if b>>i&1 and not b>>q&1))
    colors=sorted(set(map(sym,range(8))))
    assert sorted(sum(colors,()))==list(range(8))
    bits=[sum(1<<q for q in c)for c in colors]
    def sig(s):return tuple(sorted(tuple((i&b).bit_count() for b in bits) for i in s))
    pp,V,rows=build(v)
    d={}
    for h,r in zip(pp,rows):
        w=Counter()
        for s,a in r.items():w[sig(s)]+=a//(-2)**len(s)
        assert sig(h) not in d or d[sig(h)]==w
        d[sig(h)]=w
    A=list(d.values())
    assert len(pp[0])==8
    total=Counter(A[0])
    for i,q in dual[str(j)]:
        t=Q(q['num'],q['den'])
        assert t>0
        if '--red' in sys.argv and j==5:t+=1
        for k,x in A[i].items():total[k]+=x*t
    assert all(v==0 for k,v in total.items() if k),'residual coefficient'
    assert total[()]<=48
    cert[str(j)]=dict(cap=rat(total[()]),colors=list(map(list,colors)),rows=len(d))
assert set(cert)==set(dual)=={'5','6','7','9','10'}
tails={t[0]:t[4] for t in json.loads((root/'cb25_centroid.json').read_text())['rows']}
assert (tails[8],tails[10])==(1414,1)
tail=46*tails[8]+142*tails[10]
assert tail==65186
doc=dict(cells=cert,tail_trillionths=rat(Q(tail)))
out=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(out.read_text())==doc
print('PASS',tail,[v['cap'] for v in cert.values()])
