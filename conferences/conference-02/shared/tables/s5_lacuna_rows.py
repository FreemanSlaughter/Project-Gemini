"""Check LHS minus RHS of the exceptional-size identity directly in p,r,1 coordinates.
A prefix B of mass b has row sum_{i in B} i*p_i + sum_{i<=n-b}p_i
-(-1)^len(B)*(r_{n-b}-r_{n-b-1})-1. Prime row = a((n,)).
--generate finds multipliers, ordinary replay only adds scalar multiples.
"""
import sys,json
from fractions import Fraction as F
from pathlib import Path
assert __debug__
def rat(t):return dict(num=t.numerator,den=t.denominator)
def add(x,y,t=1):return [i+t*j for i,j in zip(x,y)]
def scale(x,t):return [i*t for i in x]
def run(h,given=None):
    n=2*h+1
    z=[F(0)]*(2*n+1)
    def a(L):
        v=z[:]
        for i in L:
            v[i-1]+=i
            v[n+i-1]+=(-1)**len(L)*i
        return v
    def eq(B):
        if B=='prime':return a([n])
        m=n-sum(B)
        v=z[:]
        for i in B:v[i-1]+=i
        for i in range(m):v[i]+=1
        v[n+m-1]-=(-1)**len(B)
        v[n+m-2]+=(-1)**len(B)
        v[-1]=-1
        return v
    def Y(i):return scale(a([i,i,n-2*i]),F(1,2))
    def fill(i):
        t=n-i
        J=[2]*(1-t%2)+[1]*(t-2*(1-t%2))
        v=a([i]+J)
        for j in J:v=add(v,Y(j))
        return v
    goal=z[:]
    goal[0]=n*(1-F(1,h))
    goal[-1]=-1
    goal=add(goal,add(a([1,h,h]),Y(1),-1),F(1,4*h))
    goal=add(goal,a([h,h+1]),F(1,h+1))
    goal=add(goal,a([h-1,h+2]),F(1,h+2))
    goal=add(goal,fill(h),F(1,2*h)-F(1,h+1))
    goal=add(goal,fill(h-1),-F(1,h+2))
    if given is None:
        rows=['prime',[],[1],[2,2]]+[[b] for b in range(3,h)]+[[1]*b for b in range(2,h)]+[[2]+[1]*(b-2) for b in range(2,h)]
        basis={}
        for j,B in enumerate(rows):
            v=eq(B)
            co=[F(i==j) for i in range(len(rows))]
            for i,(w,c) in basis.items():
                co=add(co,c,-v[i])
                v=add(v,w,-v[i])
            if any(v):
                i=next(i for i,x in enumerate(v) if x)
                basis[i]=scale(v,1/v[i]),scale(co,1/v[i])
        co=[F(0)]*len(rows)
        v=goal[:]
        for i,(w,c) in basis.items():
            co=add(co,c,v[i])
            v=add(v,w,-v[i])
        assert not any(v),(h,v)
        given=[dict(prefix=B,multiplier=rat(c)) for B,c in zip(rows,co) if c]
    v=z[:]
    for x in (given[1:] if '--red' in sys.argv else given):
        c=x['multiplier']
        v=add(v,eq(x['prefix']),F(c['num'],c['den']))
    assert v==goal,(h,'coefficient mismatch')
    return given
p=Path(__file__).with_suffix('.json')
hs=[6,7,8,10,12,15]
if '--generate' in sys.argv:
    doc=dict(framework='r25_additive lhs minus rhs with Y_i=a(i,i,n-2i)/2 in RHS including fills. Prime row a(n), prefix rows as in script.',rows={str(h):run(h) for h in hs})
    p.write_text(json.dumps(doc,indent=1)+'\n')
for h in hs:print(h,len(run(h,json.loads(p.read_text())['rows'][str(h)])))
