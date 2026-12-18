# Evaluate the closed-form second-moment dual g(y) = b.y - sqrt(Mq * sum_{L!=prime} min(r,0)^2 / w_L) at a stored y (exact, rational upper bound on sqrt).
import sys, json
from fractions import Fraction as Fr
from math import factorial, isqrt
from collections import Counter
d=json.load(open(sys.argv[1])); n=d["n"]; h=n//2; Mq=Fr(sys.argv[2]) if len(sys.argv)>2 else Fr(2)
def parts(t,mx):
    if t==0: yield (); return
    for p in range(min(t,mx),0,-1):
        for r in parts(t-p,p): yield (p,)+r
def z(C):
    v=1
    for c,k in Counter(C).items(): v*=(c**k)*factorial(k)
    return v
L=list(parts(n,n)); Li={l:i for i,l in enumerate(L)}; NF=factorial(n)
y=[Fr(s) for s in d["y"]]; DEN=max(v.denominator for v in y); Y=[int(v*DEN) for v in y]
ri=[0]*len(L)
for u in range(1,h+1): ri[Li[(n-u,u)]]=NF//(n-u)*DEN
by=Fr(0)
for i,bb in enumerate(d["prefixes"]):
    bb=tuple(bb); s=0
    for C in parts(n-sum(bb),n):
        wC=NF//z(C); s+=wC
        if Y[i]: ri[Li[tuple(sorted(bb+C,reverse=True))]]-=Y[i]*wC
    by+=y[i]*Fr(s,NF)
P=Li[(n,)]; S=Fr(0)
for j,l in enumerate(L):
    if j!=P and ri[j]<0: S+=Fr(ri[j]**2*z(l),(NF*DEN)**2)
K=10**20; X=Mq*S; up=Fr(isqrt(X.numerator*K*K//X.denominator)+1,K)
lb=by-up; print("n=%d g(y) >= %.9f  V >= %.6f"%(n,float(lb),float(lb/Fr(6931471808,10**10))))
if len(sys.argv)>3:
    cl=Fr(sys.argv[3]); print("claim V >= %s holds: %s"%(sys.argv[3], lb>cl*Fr(6931471808,10**10)))
