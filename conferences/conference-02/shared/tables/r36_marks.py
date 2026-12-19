"""Double blocks. Quarter-square price and a two-mark lower correction."""
from fractions import Fraction as F
from math import factorial,isqrt,prod
from collections import Counter

def parts(n,j=1):
    if n==0: yield ()
    for i in range(j,n+1):
        for suffix in parts(n-i,i):
            yield (i,)+suffix

def masses(n):
    R=n//4
    W=Counter()
    for p in parts(n):
        if len(p)==1:continue
        a=list(range(R,0,-1))
        for i in p:
            if i>=R:break
            for j in range(R-i):
                a[j]-=a[j+i]
        if a[0]:
            z=prod(p)*prod(map(factorial,Counter(p).values()))
            W[p[0]]+=F(n*a[0]**2,R**2*z)
    return W

def price(n,W,k):
    def r(i):
        a=isqrt(k*n*n//(1000*i*i))
        return a+int(a*(a+1)*1000*i*i < k*n*n)
    B=4-sum(w*(F(k*n,2000*r(i)*i)+F((r(i)+1)*i,2*n)) for i,w in W.items())
    lo=min(F(i*(2*r(i)+1),2*n) for i in (1,2))
    hi=max(F(i*r(i),n) for i in (1,2))
    K=F(16,n)
    bonus=max(0,3*K*max(0,lo-1)**2/(10*hi)-K*sum(F(i,8*n*r(i)) for i in (1,2)))
    return B,bonus
if __name__=='__main__':
    for n in [16,20,24,28,32]:
        W=masses(n)
        for k in [1010,1470,1480,1490,1500]:
            b,d=price(n,W,k)
            print(n,k,*(round(float(x),7) for x in [b,d,b+d]),b+d if k==1480 else "")
