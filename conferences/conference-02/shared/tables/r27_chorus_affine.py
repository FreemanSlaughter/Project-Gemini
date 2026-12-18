"""Standalone rational dual replay. Run beside r24_middle.py and the two R26 inputs."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from r24_middle import shapes
import json,sys
assert __debug__
path=Path(__file__).with_suffix('.json')
def rat(t):return {'num':t.numerator,'den':t.denominator}
def read(z):return Q(z['num'],z['den'])
@lru_cache(None)
def row(v):
    n=sum(v); k=len(v)
    S=[0]
    for x in v:S.extend([s+x for s in S])
    assert min(v)>0 and all(2*s!=n for s in S)
    A=[int(2*s<n) for s in S]
    assert max(j.bit_count() for j,t in enumerate(A) if t)<=6
    for i in range(k):
        b=1<<i
        for j in range(len(A)):
            if not j&b:A[j]-=A[j|b]
    B=[(-1)**(k+j.bit_count())*a for j,a in enumerate(A)]
    r=[0]*12
    for j,t in enumerate(B):
        if j and t:
            h=2*j.bit_count()-2
            r[h]-=t
            r[h+1]-=t*S[j]
    return (1+sum(B),sum(map(abs,B[1:])),tuple(Q(x,n if j%2 else 1) for j,x in enumerate(r)))
def price(v,eps,delta):
    c,l,r=row(v)
    return c+eps*l+delta
def targets():
    for k in [6,8,10]:
        for i,(V,F,g) in enumerate(shapes(k,15)):
            def K(v):
                S=[0]
                for x in v:S.extend([s+x for s in S])
                return sum((-1)**j.bit_count()*(2*s-sum(v)) for j,s in enumerate(S) if 2*s<sum(v))
            if min(map(K,V))<0:yield k,i,V
if __name__=='__main__':
    data=json.loads(path.read_text())
    eps=Q(1,100);delta=Q(1,4)
    assert read(data['eps'])==eps and read(data['delta'])==delta
    if '--red' in sys.argv:delta=Q(3,10)
    tests=[tuple(v) for v in data['tests']]
    for v in tests:
        assert 2<=len(v)<=9 and min(v)*5000>sum(v)
        S=[0]
        for x in v:S.extend([s+x for s in S])
        assert min(abs(sum(v)-2*s) for s in S)*2500>sum(v)
    maxima={k:Q(0) for k in [6,8,10]}
    total=0;indices=[]
    for k,i,V in targets():
        indices.append([k,i])
        for v in V:
            ds=data['duals'][total]
            total+=1
            assert ds['vertex']==list(v)
            u=[(tests[j],read(w)) for j,w in ds['weights']]
            assert all(w>0 for t,w in u)
            for h,x in enumerate(row(v)[2]):
                assert x+sum(w*row(t)[2][h] for t,w in u)==0
            cost=price(v,eps,delta)-2+sum(w*price(t,eps,delta) for t,w in u)
            maxima[k]=max(maxima[k],cost)
    assert total==len(data['duals']) and indices==data['cells'] and len(indices)==18
    root=path.parent
    if not (root/'r26_chorus_reference.json').exists():root=root.parents[2]/'shared/tables'
    R=json.loads((root/'r26_chorus_reference.json').read_text())['rationals']
    tail=json.loads((root/'cb25_centroid.json').read_text())['rows']
    masses={6:-read(R['six_signs_lo']),**{k:Q(sum(r[4] for r in tail if r[0]==k),10**12) for k in (8,10)}}
    threshold=Q(14,100)-Q(40020915,10**9)-read(R['positive'])-read(R['negative'])
    gap=threshold-sum(masses[k]*maxima[k] for k in maxima)
    print('tests, vertices, maxima, gap',len(tests),total,maxima,gap)
    assert gap>0,'replaying the same dual at increased defect loses the margin'
    assert len(tests)==86 and total==156
    assert maxima[6]<Q(3862,1000) and maxima[8]<13 and maxima[10]<55
    assert masses=={6:Q(188103549,10**12),8:Q(1414,10**12),10:Q(1,10**12)}
    assert threshold==Q(737206463,10**12)
    assert threshold-(Q(3862,1000)*188103549+13*1414+55)/10**12==Q(5366059881,5*10**14)>0
    assert {str(k):rat(v) for k,v in maxima.items()}==data['maxima']
    assert rat(threshold)==data['threshold'] and rat(gap)==data['gap']
