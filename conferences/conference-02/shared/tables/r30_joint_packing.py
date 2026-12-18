"""First fit in descending order, measured against the two threshold tests."""
import json
import sys
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions are required")

def rat(q):
    return {"num":q.numerator,"den":q.denominator}

def pack(s,rho,close=False):
    blocks=[]
    for w in s:
        for B in (blocks[-1:] if close else blocks):
            if sum(B)+w<rho:
                B.append(w)
                break
        else:
            blocks.append([w])
    return blocks

def verify(s,g,k,rho,hard=False):
    b=s[0]
    assert k*b<rho and k>=1 and sorted(s,reverse=True)==list(s)
    W=sum(s)
    n=g*k+1
    q=Q(rho,k+1)
    T=n*q
    U=(g*(k+1)+1)*Q(rho,k+2)
    V=(n+1)*q
    light=len(s)<n or sum(s[n-k-1:n])<rho
    eligible=(W<T or (light and (((g<=k+3 or b<=q) and W<U)
                                  or (g>k+3 and W<=V))))
    P=pack(s,rho,'--red-next' in sys.argv)
    assert all(sum(B)<rho for B in P)
    assert not eligible or len(P)<=g, ("lost slot",s,P)
    if hard:
        assert eligible
    def price(B):
        return sum(min(x,Q(x*x,rho-x)) for x in B)
    for j in range(1,len(P)):
        y=P[j][0]
        for i in range(j):
            assert sum(x for x in P[i] if x>=y)+y>=rho
            assert price(P[i])>=y
    L=sum(B[0] for B in P)
    C=b+sum(price(B) for B in P[:-1])
    assert L<=C
    if '--red' in sys.argv:
        assert L<C, ("equality survives",s,L,C)
    return eligible,len(P),L,C

def sweep(g,k,rho,b,N):
    total=joint=close_misses=tight=0
    for n in range(1,N+1):
        for s in combinations_with_replacement(range(b,0,-1),n):
            ok,r,L,C=verify(s,g,k,rho)
            total+=1
            if ok:
                joint+=1
                close_misses+=int(len(pack(s,rho,True))>g)
                tight+=int(r==g and L==C)
    return dict(g=g,k=k,rho=rat(rho),max_label=rat(b),max_size=N,total=total,
                joint=joint,next_fit_failures=close_misses,equality_using_all_slots=tight)

verify((5,5),2,1,10,True)
test=(5,5,5,3,2)
verify(test,3,1,10,True)
assert len(pack(test,10,True))==4
# Feasible but outside the range. Try every pair of counts in the first slot.
counts=[(a,d) for a in range(3) for d in range(35) if 82-42<7*a+2*d<42]
assert counts==[(1,17)]
uncapped=7+2*Q(49,35)+34*Q(4,40)
assert uncapped==Q(66,5)<14
if '--red-universal' in sys.argv:
    assert 14<=uncapped, "no feasible two-slot partition meets the free bound"
data=dict(equal=dict(weights=[5,5],peak=rat(10),charge=rat(10)),
          revisit=dict(weights=test,first=pack(test,10),next=pack(test,10,True)),
          outside=dict(capacity=rat(42),slot_counts=counts,forced=rat(14),bound=rat(uncapped)))
data['runs']=[sweep(*args) for args in [(2,1,6,4,6),(4,1,6,4,9),(5,1,12,7,8),
    (3,2,12,5,10),(6,2,12,5,14),(3,3,20,6,13)]]
totals={key:sum(row[key] for row in data['runs']) for key in
        ('total','joint','next_fit_failures','equality_using_all_slots')}
data['totals']=totals
out=Path(__file__).with_suffix('.json')
raw=json.dumps(data,indent=2,sort_keys=True)+'\n'
if '--write' in sys.argv:
    out.write_text(raw)
assert out.read_text()==raw
print('PASS',totals)
