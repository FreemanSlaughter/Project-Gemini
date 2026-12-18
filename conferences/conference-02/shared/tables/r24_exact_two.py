"""Replay sharp minimum for a symmetric occupancy moment problem (formal moments only)."""
from fractions import Fraction as Q
from math import comb
from collections import Counter
import json,sys
def moment(d,j): return sum((comb(s,j)*p for s,p in d.items()),Q(0))
def law(active,R):
    d=Counter()
    for n,p in active.items():
        for s in range(n+1): d[s]+=p*comb(n,s)*R**s*(1-R)**(n-s)
    return d
def rat(x): return dict(num=str(x.numerator),den=str(x.denominator))
def check(active,R,L,rows,key=None):
    k=max(3,max(active))
    ref=law(active,R)
    u,v,w=[moment(ref,j) for j in (1,2,3)]
    assert 1-u+2*v/3>=0
    assert 3*w >= v*(u-2*R)
    B=L*w
    if v<=u:
        b=min(B,v/3)
        out={0:1-u+v-b,1:u-2*v+3*b,2:v-3*b,3:b}
        branch='small'
    else:
        m=2*v/u
        a=int(m)
        out={a+1:u*(a+1-m)/(a+1)}
        if m>a: out[a+2]=u*(m-a)/(a+2)
        out[0]=1-sum(out.values())
        branch='large'
    assert min(out.values())>=0 and max(out)<=k
    assert all(moment(out,j)==moment(ref,j) for j in range(3))
    assert moment(out,3)<=B
    assert all(moment(out,j)<=moment(ref,j) for j in range(4,k+1))
    assert out.get(2,0)==max(0,v-3*B)
    if key:
        rows.update({key+'_'+s:rat(x) for s,x in [('u',u),('v',v),('w',w),('B',B),('min2',out.get(2,0))]})
    return branch,out.get(2,0)
def main():
    rows={}
    checks=Counter()
    for R in (Q(1,2), Q(1,4),Q(1,8),Q(3,10)):
        for L in (Q(1), Q(2),Q(5,4)):
            for n in range(51):
                for active in ({n:Q(1)}, {n:Q(2,3),n+1:Q(1,3)} if n<50 else {50:Q(2,3),0:Q(1,3)}):
                    branch,res=check(active,R,L,rows)
                    checks[branch]+=1
    check({8:Q(1)},Q(1,2),Q(1),rows,'large')
    check({4:Q(1)},Q(1,4),Q(2),rows,'green')
    _,red=check({4:Q(1)},Q(1,4),Q(199,100),rows,'red')
    assert red==Q(3,1600)
    if '--red' in sys.argv: assert red==0,'triple cap 1.99 w forces P(K=2) >=3/1600'
    print(json.dumps(dict(tier='Elementary',framework='Symmetric formal occupancy data, k>=3, R<=1/2',
        note='Formal activation laws only. Red test N=4,R=1/4 is a box example, no simplex asserted.',checks=checks,rationals=rows),indent=2))
if __name__=='__main__': main()
