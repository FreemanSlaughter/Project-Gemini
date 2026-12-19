"""Integer replay of the affine mark certificate. No solver required."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json,sys

data=json.loads(Path(__file__).with_suffix('.json').read_text())
N,D=data['n'],data['den']
a=N//7
assert N==70 and D>0
price={tuple(t):v for t,v in data['prices']}
def mark(row):
    if not row: return D
    t=tuple(i for i,b in row)
    c,*w=price[t]
    slope=dict(zip(sorted(set(t)),w,strict=True))
    value=c+sum(slope[i]*b for i,b in row)
    assert value>=0
    return value

# All unordered vertices with their incident open bins, including repeated entries.
def vertices(k,left,lo=(a,0)):
    if not k:
        if not left: yield ()
        return
    for i in range(lo[0],left//k+1):
        for b in (0,1):
            if (i,b)>=lo:
                for t in vertices(k-1,left-i-b,(i,b)):
                    yield ((i,b),)+t
for k in range(2,7):
    costs=[sum((-1)**(k-1-j)*sum(map(mark,combinations(v,j))) for j in range(k))
           for v in vertices(k,N) if 0<sum(b for i,b in v)<k]
    print(k,len(costs),max(costs))
    assert max(costs)<=0

# Integrate 1-w(t)-w(1-t) against dt/(t(1-t)). Log enclosure to 16 terms.
def logstep(i):
    z=F(1,2*i+1)
    lo=2*sum(z**j/j for j in range(1,32,2))
    return lo,lo+2*z**33/(33*(1-z*z))
V=F(0)
for i in range(a,N//2):
    j=N-i-1
    l,r=[D-mark(((i,b),))-mark(((j,1-b),)) for b in (0,1)]
    for coef,index in ((l-i*(r-l),i),(l+(N-i)*(r-l),j)):
        V+=F(coef,D)*logstep(index)[coef<0]
print('yield floor in billionths',V*10**9//1)
assert V>(F(97,100) if '--red' in sys.argv else F(96429213,10**8))

# Limit the advantage lost when raising the cutoff to .159.
left=F(1,7)
right=F(159,1000)
def cap(x):return F(878,10000)-F(156,100)*(x-left)
for i in (10,11):
    for b in (0,1):
        x=F(i+b,N)
        h=1-F(mark(((i,b),))+mark(((N-i-1,1-b),)),D)
        assert h-(7*x-1)/2<=cap(x)
def logbounds(t):
    z=(t-1)/(t+1)
    assert 0<=z<1
    lo=2*sum(z**j/j for j in range(1,64,2))
    return lo,lo+2*z**65/(65*(1-z*z))
loss=cap(0)*logbounds(right/left)[1]+cap(1)*logbounds((1-left)/(1-right))[0]
ramp=logbounds(F(4,3))[1]+3*logbounds(F(3,2))[1]-logbounds(F(3))[0]/2
assert loss<F(9505,10**6) and ramp<F(954772,10**6)
assert V-ramp-loss>F(15,10**6)
