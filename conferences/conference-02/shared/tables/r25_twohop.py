"""Geometry only. All charges and thresholds in millionths. No line bounds claimed."""
import sys,json
from bisect import bisect_right as br
if not __debug__:raise RuntimeError("enable assertions")
P=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
T=[55143,54063,52605,50310,44820,38996]
V=[20001,20001,20001,19656,17215,15418]
prices=[[62,52,43,36,30,25],[190,165,143,124,107,93],[427,380,338,301,268,238],
        [772,699,632,572,518,469],[1177,1083,996,917,843,776],[1660,1542,1433,1331,1236,1177]]
assert all(sorted(t,reverse=True)==t for t in prices)
assert all(a[0]<=b[-1] for a,b in zip(prices,prices[1:]))
def branch(t,i,fn):
    p=P[i]
    assert p<=len(t),t
    if len({x%p for x in t})<p:fn(t,i+1)
    else:
        for j in range(1,p):fn([x for x in t if x%p!=j],i+1)
def size(t,i):
    if len(t)>=28:branch(t,i,size)
size(list(range(125)),0)
def upper(t):
    ends=[br(t,x+124) for x in t]
    z=br(t,0)-1
    deg=[min(26,max(21,y-j-1)) for j,y in enumerate(ends)]
    bins=[]
    for i in range(br(t,-125),z):
        d=deg[i];v=u=0
        for j in range(br(t,t[i]-125),i):
            p=prices[deg[j]-21][0]
            v+=p
            u+=p*min(d,ends[j]-i-1)
        tier=max(0,min(5,((T[d-21]-v)*d-3*u)//(6000*d)))
        bins.append((prices[d-21][tier],ends[i]-1-z))
    v=sum(p for p,k in bins)
    for d in range(21,deg[z]+1):
        u=sum(p*min(k,d) for p,k in bins)
        if v>V[d-21] or d*v+3*u>d*T[d-21]:return False
    return True
counts=[0]*len(P)
def check(t,i):
    counts[i]+=1
    if i<4 or not upper(t):branch(t,i,check)
red=[-108,-106,-102,-90,-88,-82,-78,-76,-66,-60,-52,-46,-40,-36,-28,-22,-18,-12,-10,-6,0,2,8,14,20,24,30,32,38,42,44,48,50,60,72,74,78,80,90,92,98,102,104,108,122]
assert all(len({x%p for x in red})<p for p in P)
if '--red' in sys.argv:
    prices=[[p[0]]*6 for p in prices]
    assert upper(red),'flat prices violate the joint bound'
    raise RuntimeError('red did not fail')
check(list(range(-248,125)),0)
def rat(x):return dict(num=str(x),den='1000000')
print(json.dumps(dict(counts=counts,T=list(map(rat,T)),V=list(map(rat,V)),prices=[list(map(rat,row)) for row in prices],step=rat(6000),red=red),indent=2))
