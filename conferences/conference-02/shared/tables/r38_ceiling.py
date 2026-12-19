"""R38 Island 2. Minimum possible largest composite density for T=0 and
B,C <= 1. Exact marks of size <=12 on 30 labels. No optimizer needed.
"""
from r37_mark_radius import Q, Path, json, parts, z, Counter, prod
from math import comb,lcm
d=json.loads(Path(__file__).with_suffix('.json').read_text())
V=list(parts(30))[:-1]
P=[p for j in range(13) for p in parts(j)]
pp=[list(Counter(p).items()) for p in P]
rhs=[Q(1,z(p)) for p in P]+[Q(29),Q(406)]
y=list(map(Q,d['y']))
cap=Q(d['cap'])
assert len(y)==len(rhs)==274 and y[0]==1 and y[-1]<0 and y[-2]<0
h=[Q(0)]*len(V)
for i in d['U']:h[i]=cap
for i,t in d['F']:h[i]=Q(t)
assert min(h)>=0 and max(h)==cap
den=lcm(*(a.denominator for a in y))
Y=[int(a*den) for a in y]
sums=[Q(0)]*len(y)
s={}
for v,a in zip(V,h):
    r=Counter(v)
    row=[prod(comb(r[j],k) for j,k in p) for p in pp]+[
        2*prod(v) if len(v)==2 else 0,6*prod(v) if len(v)==3 else 0]
    if a:
        prob=a/z(v)
        for j,x in enumerate(row):
            if x:sums[j]+=prob*x
    s[v]=Q(sum(t*x for t,x in zip(Y,row)),den*z(v))
    if s[v]>0:assert a==cap
    if s[v]<0:assert not a
assert sums==rhs
N=sum(a*t for a,t in zip(y,rhs))
D=sum(t for t in s.values() if t>0)
assert N==D*cap and D>0 and Q(2723986,100000)<cap<Q(2723987,100000)
budget=sum(abs(a)*t for a,t in zip(y[:-2],rhs))
assert 30*(N-budget/2000-2*D)>Q(168,10000)
assert 30*(N+(29*y[-2]+406*y[-1])/50-2*D)>Q(29,1000)
assert sum(t>0 for t in s.values())==249
assert sum(t<0 for t in s.values())==5061
assert [v for v,t in s.items() if t>0 and len(v)<=3]==[(4,13,13)]
assert max(s,key=s.get)==(1,3,13,13)
print('cap',float(cap),'30N,30D,30err',float(30*N),float(30*D),float(30*budget))
print('T for B,C<=1, h_pos<=2 and .0005 errors',float(30*(N-budget/2000-2*D)))
print('T for B,C<=1.02, h_pos<=2, exact',float(30*(N+(29*y[-2]+406*y[-1])/50-2*D)))
