"""One common F(length,total) on the 255 pair. Python integer replay."""
from pathlib import Path
from fractions import Fraction
import sys,json
assert __debug__
path=Path(__file__).with_suffix('.json')
def rat(x,d):
    t=Fraction(x,d)
    return dict(num=t.numerator,den=t.denominator)
A=(23,25,44,46,47,70)
B=(23,24,25,44,46,93)
def merges(L):
    if not L:
        yield ()
        return
    for v in merges(L[1:]):
        yield (L[0],)+v
        for i,x in enumerate(v):
            yield v[:i]+(x+L[0],)+v[i+1:]
def cover():
    V=set()
    for L in (A,B):
        for i,m in enumerate(L):
            rest=tuple(2*x for x in L[:i]+L[i+1:])
            for h in range(m+1):
                V.update(tuple(sorted(v)) for v in merges(rest+(h,2*m-h)))
    return sorted(V)
def score(L,F,unit,side=0):
    # Doubled units. For a tie a chosen odd position becomes smaller on side +1.
    k=len(L);S=[0];odd=0
    for j,x in enumerate(L):
        if x%2 and not odd:odd=1<<j
        S.extend([s+x for s in S])
    assert sum(L)==510
    W=[int(s<255 or (s==255 and side!=0 and bool(i&odd)==(side>0))) for i,s in enumerate(S)]
    for j in range(k):
        b=1<<j
        for i in range(1<<k):
            if not i&b:W[i]-=W[i|b]
    return unit+(-1)**k*sum(w*F(i.bit_count(),S[i]) for i,w in enumerate(W) if w)
def dbl(L):return tuple(2*x for x in L)
if '--generate' in sys.argv:
    raw=json.loads(Path('r27/cutdata.json').read_text())
    coeff=[[j,s,rat(v,1000)] for j,s,v in raw]
else:
    coeff=json.loads(path.read_text())['coeff']
D={}
for j,s,q in coeff:
    assert 0<=j<=5 and 0<=s<=255 and (j,s) not in D
    assert q['den']>0 and 1000%q['den']==0
    D[j,s]=q['num']*(1000//q['den'])
assert D[0,0]==1000 and len(D)==765 and all(j and abs(v)<=800 for (j,s),v in D.items() if (j,s)!=(0,0))
def F(j,s):return D.get((j,s),0)
def G(j,s):return (13,9,7,9,-7)[j]
coarse={tuple(sorted(v)) for L in [A,B] for v in merges(dbl(L))}
assert len(coarse)==261
assert [score(dbl(v),G,13) for v in [A,B]]==[52,0]
assert all(0<=score(v,G,13)<=52 for v in coarse)
red0=score(dbl((1,24,25,44,46,115)),G,13)
assert red0==-52
if '--red-count' in sys.argv:assert red0>=0,'transferring 22 from 23 to 93 defeats length alone'
ends={dbl(A):4000,dbl(B):0,(510,):0}
V=cover()
counts=[0]*4
lo=4000;hi=0
for v in V:
    odd=sum(x%2 for x in v)
    assert odd in (0,2)
    counts[0 if not odd and v[0] else 1 if not odd else 2]+=1
    for side in ([0,1,-1] if odd else [0]):
        y=score(v,F,1000,side)
        counts[3]+=1
        if v in ends:assert y==ends[v]
        else:
            lo=min(lo,y);hi=max(hi,y)
            assert 0<y<4000
        if max(v)>255 and len(v)>1:assert 200<=y<=1800
assert set(ends)<=set(V)
red=score(dbl((1,22,1,24,44,46,47,70)),F,1000)
print(counts,lo,hi,red)
assert counts==[28938,261,33036,128307] and (lo,hi,red)==(146,3737,-1712)
data=dict(scope='Fixed A and B, one arbitrary binary split then any merges. Local only.',
          counts=dict(zip(['integer','zero','half','side_checks_including_knots'],counts)),
          interior=[rat(lo,1000),rat(hi,1000)],red=rat(red,1000),count_red=rat(red0,13),
          count_coeff=[rat(G(i,0),13) for i in range(5)],coeff=coeff)
if '--generate' in sys.argv:path.write_text(json.dumps(data,separators=(',',':'))+'\n')
assert json.loads(path.read_text())==data
if '--red' in sys.argv:assert red>=0,'simultaneous splits of 23 and 25 defeat this witness'
