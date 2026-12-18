"""Sharp cubic scalar threshold. --red demands strict success at 21."""
import json, sys
from fractions import Fraction as Q
from math import lcm, prod
from pathlib import Path
if not __debug__:
    raise RuntimeError("assertions required")

def rat(x):
    return dict(num=x.numerator, den=x.denominator)

def integers(xs):
    den=lcm(*(x.denominator for x in xs))
    return dict(nums=[int(x*den) for x in xs], den=den)

def verify(N,nodes,goal):
    assert len(nodes)==len(set(nodes))==4 and list(nodes)==sorted(nodes)
    assert all(1<=t<=N and (t-j)%2==1 for j,t in enumerate(nodes))
    w=[prod(Q(v,v-u) for v in nodes if v!=u) for u in nodes]
    assert all(sum(a*t**k for a,t in zip(w,nodes))==int(k==0) for k in range(4))
    assert all(a*(-1)**j>0 for j,a in enumerate(w))
    c=[Q(0)]*4
    for j,u in enumerate(nodes):
        p=[Q((-1)**j)]
        for v in nodes:
            if u==v: continue
            p=[(a-b*v)/(u-v) for a,b in zip([0]+p,p+[0])]
        c=[a+b for a,b in zip(c,p)]
    h=integers(c)
    margins=[h['den']+(-1)**t*sum(a*t**k for k,a in enumerate(h['nums'])) for t in range(1,N+1)]
    assert min(margins)>=0 and all(margins[t-1]==0 for t in nodes)
    assert 1+c[0]==1+sum(map(abs,w))==goal
    print(N, nodes, integers(w), h, goal)
    return dict(N=N,nodes=nodes,weights=integers(w),coeff_low_to_high=h,
                margins_scaled=margins,density=rat(goal))

a=verify(21,(1,6,15,20),Q(176,57))
b=verify(22,(1,6,17,22),Q(104,35))
assert Q(104,35)<3<Q(176,57)
s=sum(Q(1,j*j) for j in range(1,11))+Q(1,10)
assert s<Q(5,3)
x=Q(5,21)
assert 1+(1+2*x)/(1-x)==Q(47,16)<3
if '--red' in sys.argv:
    assert a['density']['num']<3*a['density']['den'], '21 copies still allow density 176/57'
res=dict(scope="scalar alternating polynomial only, sign row 1+(-1)^t Q(t)>=0",
         cubic=[a,b],sum_square_reciprocal_upper=rat(s),square_nodes_m7_cap=rat(Q(47,16)))
out=Path(__file__).with_suffix('.json')
if out.exists():
    assert json.loads(out.read_text())==json.loads(json.dumps(res))
else:
    out.write_text(json.dumps(res,indent=2)+'\n')
