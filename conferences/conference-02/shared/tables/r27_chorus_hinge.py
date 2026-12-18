"""Exact C126 replay, next to r24_middle.py, r26_chorus_reference.json, cb25_centroid.json."""
from r24_middle import shapes,clip
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json,sys
assert __debug__
path=Path(__file__).with_suffix('.json')
def rat(t):return {'num':t.numerator,'den':t.denominator}
def read(z):return Q(z['num'],z['den'])
@lru_cache(None)
def lin(v):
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
    r=[0]*18
    for j,t in enumerate(B):
        if j and t:
            h=3*j.bit_count()-3
            r[h]-=t
            r[h+1]-=t*S[j]
            r[h+2]-=t*max(3*S[j]-n,0)
    return (1+sum(B),sum(map(abs,B[1:])),tuple(Q(x,n if j%3 else 1) for j,x in enumerate(r)))
def split(V,F):
    k=len(V[0])
    def rec(V,F,j):
        for h in range(j,1<<k):
            J=[i for i in range(k) if h>>i&1]
            def l(v):return 3*sum(v[t] for t in J)-sum(v)
            if min(map(l,V))<0<max(map(l,V)):
                for sg in (-1,1):
                    yield from rec(*clip(V,F,lambda v:sg*l(v)),h+1)
                return
        yield from V
    return sorted(set(rec(V,F,1)))
def signs(v):
    k=len(v);n=sum(v); S=[0]
    for x in v:S.extend([s+x for s in S])
    m=[int(2*s<n) for s in S]
    assert all(15*s<=7*n or 15*s>=8*n for s in S)
    val=sum((-1)**j.bit_count()*(2*s-n) for j,s in enumerate(S) if m[j])
    for i in range(k):
        for j in range(1<<k):
            if not j&(1<<i):m[j]-=m[j|(1<<i)]
    return val,sum(map(abs,m))
def verify():
    data=json.loads(path.read_text())
    eps,delta=read(data['eps']),read(data['delta'])
    assert (eps,delta)==(Q(1,100),Q(1,4))
    if '--red' in sys.argv:delta=Q(3,10)
    def P(v):
        c,l,r=lin(v)
        return c+eps*l+delta*(2*max(v)<sum(v))
    tests=[tuple(v) for v in data['tests']]
    for v in tests:
        assert 2<=len(v)<=10 and min(v)>0 and sum(v)<5000 and sum(v)%3
        lin(v)
    mx={};idx=0;tail={}
    for k in (6,8,10):
        for i,(V,F,g) in enumerate(shapes(k,15)):
            a,l=zip(*map(signs,V))
            if min(a)>=0:continue
            assert max(l)==min(l)
            if k>6:
                tail[k]=max(tail.get(k,0),max(l))
                continue
            if i==10:assert max(a)<=0
            mx[i]=Q(0)
            for v in split(V,F):
                d=data['duals'][idx];idx+=1
                assert list(v)==d['vertex']
                terms=[(tests[j],read(w)) for j,w in d['weights']]
                assert all(w>0 for t,w in terms)
                for j,x in enumerate(lin(v)[2]):
                    assert x+sum(w*lin(t)[2][j] for t,w in terms)==0
                mx[i]=max(mx[i],P(v)-2+sum(w*P(t) for t,w in terms))
    assert idx==len(data['duals'])==123 and len(tests)==138
    assert list(mx)==data['cells'] and tail=={8:351,10:2561}
    root=path.parent
    if not (root/'cb25_centroid.json').exists():root=root.parents[2]/'shared/tables'
    R=json.loads((root/'r26_chorus_reference.json').read_text())['rationals']
    rows=json.loads((root/'cb25_centroid.json').read_text())['rows']
    S=10**12
    assert -read(R['six_signs_lo'])*S==188103549 and -read(R['six10_lo'])*S==82960171
    assert [sum(r[4] for r in rows if r[0]==k) for k in [8,10]]==[1414,1]
    target=S*(Q(14,100)-Q(40020915,10**9)-read(R['positive'])-read(R['negative']))
    assert target==737206463
    def bound(d,h):
        return d*188103549+max(h-d,0)*82960171+32*(351*1414+2561)+delta*1415
    d=max(x for j,x in mx.items() if j!=10)
    exact=bound(d,mx[10])
    print('vertices',idx,'tests',len(tests),'margin sign',(target>exact)-(target<exact))
    assert exact<target,'the same hinge dual loses the margin at defect 3/10'
    assert d<Q(363,100) and mx[10]<Q(399,100)
    cap=bound(Q(363,100),Q(399,100))
    summary=dict(maxima={str(i):rat(v) for i,v in mx.items()},cap=rat(cap/S),gap=rat((target-cap)/S),target=rat(target/S))
    print('cap and gap',cap/S,(target-cap)/S)
    if '--generate' in sys.argv:
        data.update(summary)
        path.write_text(json.dumps(data,separators=(',',':'))+'\n')
    assert all(data[k]==v for k,v in summary.items())
if __name__=='__main__':verify()
