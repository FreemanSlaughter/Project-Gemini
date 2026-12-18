"""Exact number of pairs longer than t in any admissible 34-tuple.
Translate the minimum to 0 and halve. For fixed endpoints <= 2t, all
center points are free. Remaining points move inward on each side.
"""
from math import comb
from fractions import Fraction as Q
import json,sys
from itertools import combinations
def search(D,start):
    classes={p:[sum(1<<i for i in range(t,D//2+1,p)) for t in range(p)] for p in [3,5,7,11,13,17,19,23,29,31]}
    nodes=[0]*11;best=start;w=None
    def rec(a,j):
        nonlocal best,w
        nodes[j]+=1
        if a.bit_count()<=best:return
        if j==len(classes):
            best=a.bit_count()
            w=[2*i for i in range(D//2+1) if a>>i&1]
            return
        masks=list(classes.values())[j]
        if any(a&m==0 for m in masks):rec(a,j+1);return
        for m in sorted(masks,key=lambda m:(a&m).bit_count()):
            if m&1:continue
            rec(a&~m,j+1)
    rec((1<<(D//2+1))-1,0)
    return best,w,nodes
from itertools import combinations
def witness(D,t=128,k=34,goal=28):
    b=D//2;d=t//2
    classes=[[sum(1<<i for i in range(t,b+1,p)) for t in range(p)] for p in [3,5,7,11,13,17,19,23,29,31]]
    q=1|(1<<b)
    left=(1<<(b-d))-1
    right=((1<<(b+1))-1)^((1<<(d+1))-1)
    center=((1<<(b+1))-1)^left^right
    nodes=[0]*11
    def cheap(a):
        c=(a&center).bit_count()
        u=(a&left)^1
        v=(a&right)^(1<<b)
        l=[0]; r=[b]
        m=k-min(k-2,c)
        if m-1>=goal:return None
        while u and len(l)<m:
            x=u.bit_length()-1
            l.append(x);u^=1<<x
        while v and len(r)<m:
            x=(v&-v).bit_length()-1
            r.append(x);v^=1<<x
        best=goal;pick=None
        for i in range(max(1,m-len(r)),min(len(l),m-1)+1):
            j=m-i
            n=m-1+sum(y-x>d for x in l[1:i] for y in r[1:j])
            if n<best:
                best=n;pick=l[:i]+r[:j]+[x for x in range(b-d,d+1) if a>>x&1][:k-m]
        return pick
    def rec(a,j):
        nodes[j]+=1
        if a.bit_count()<k:return
        if j>=4:
            w=cheap(a)
            if not w:return
        if j==len(classes):
            return sorted(2*x for x in w)
        masks=classes[j]
        if any(a&m==0 for m in masks):return rec(a,j+1)
        for m in masks:
            if m&q:continue
            w=rec(a&~m,j+1)
            if w:return w
    w=rec((1<<(b+1))-1,0)
    return w,nodes
def verify(w):
    assert w[0]==0 and sorted(set(w))==w
    assert len(w)<37 and all(len({x%p for x in w})<p for p in (2,3,5,7,11,13,17,19,23,29,31))
def cap(D):
    c,w,n=search(D,0)
    verify(w)
    assert w[-1]<=D and c==len(w)
    return c
def cost(w,t):
    return sum(b-a>t for a,b in combinations(w,2))
def solve(t):
    C=cap(t)
    best=100;nodes=[]
    for D in range(156,2*t+1,2):
        # For every larger span the endpoint count only increases.
        bound=33-cap(2*t-D)+comb(max(0,33-C),2)
        if best<=bound:break
        while True:
            w,n=witness(D,t=t,goal=best)
            if w is None:break
            verify(w)
            assert len(w)==34 and cost(w,t)<best
            best=cost(w,t);W=w
        nodes.append([D,sum(n)])
    assert best<=bound
    for D in range(156,len(nodes)*2+156,2):
        assert witness(D,t=t,goal=best)[0] is None
    return dict(capacity=C,min_pairs=best,example=W,cutoff=D if not nodes else 156+2*len(nodes),tail_bound=bound,search_nodes=nodes)
assert cap(154)==33 and cap(156)==34
rows={t:solve(t) for t in range(128,156,2)}
assert rows[128]['min_pairs']==28 and rows[154]['min_pairs']==1
v=[0,2,6,8,12,18,20,26,30,32,36,42,48,50,56,62,68,72,78,86,90,96,98,102,110,116,120,128,132,138,140,146,152,156]
verify(v)
margin=Q(955507995706169844-19679649802718-135521313791279-954978513403983774-302887000899400,10**18)
assert margin==Q(71394337692673,10**18)
if '--red' in sys.argv:assert witness(158,goal=29)[0] is None,'28-pair witness beats 29'
print(json.dumps(dict(tier='Finite enumeration',framework='All admissible 34-tuples, unrestricted span. Liu v6 quantities conditional only.',rows=rows,liu_costs={t:cost(v,t) for t in rows},red='--red requires >=29, beaten at span 158',rationals={s:dict(num=x.numerator,den=x.denominator) for s,x in [('liu_margin',margin),('per_pair_128_if_uniform_28',margin/28),('per_pair_128_liu',margin/30)]}),indent=1))
