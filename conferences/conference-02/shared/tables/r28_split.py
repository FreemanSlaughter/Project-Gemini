"""Sampled Volterra estimate for the four-mode tail. See r28_discrete.md."""
from fractions import Fraction as F
from math import factorial,prod
import sys,json
from pathlib import Path
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ceil(x):return -((-x.numerator)//x.denominator)
def upper(x):return ceil(x*S)
P=F(31415926,10**7)
Q=F(31415927,10**7)
def atan(x):
    a=sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(12))
    return a,a+F(1,25*x**25)
a,b=atan(5)
d,e=atan(239)
assert P<16*a-4*e<16*b-4*d<Q
S=10**25
def sinhi(x):
    return sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(11))
def generate(M,U,K):
    z=[F(2) if 2*i==M else 2*sinhi(Q*F(min(i,M-i),M)) for i in range(M)]
    c=1/(1-Q**2/(6*M**2))
    left=[upper(c*c*(2*z[i]+z[i-1])/(6*M)) for i in range(M)]
    right=[upper(c*c*(2*z[i-1]+z[i])/(6*M)) for i in range(M)]
    Z=[upper(u) for u in z]
    N=M*U
    v=[0]+[-((-Z[i%M]*M)//i) for i in range(1,N+1)]
    for k in range(2,K+1):
        p0=upper((2*Q)**(k-1)/(M**(k-2)*factorial(k-1)*factorial(k-2)))
        # residue sums over interval starts j of P on [j/M,(j+1)/M]
        vl=[p0]+[0]*(M-1)
        vr=[p0]+[0]*(M-1)
        w=[0]
        for i in range(1,N+1):
            val=0
            r=i%M
            for j in range(M):
                val+=left[r-j]*vl[j]+right[r-j]*vr[j]
            w.append(-((-M*val)//(i*S)))
            if i<N:
                add=max(0,-((v[i]-v[i+1])//(4*i)))
                vl[r]+=v[i]+add
                vr[r]+=v[i+1]+add
        v=w
        if k>=7 and k%2:yield k,[v[i] for i in range(M//2,N+1,M//2)]
def weight(n):
    q=sum(F(c,4*n*n-f*f) for f,c in zip([1,3,5,7],[19,-21,4,-2]))
    return abs(4*n*q)/P
if __name__=='__main__':
    M,U,K,N=24,3000,71,244
    weights=[upper(weight(n)*n/2) for n in range(1,2*U+1)]
    prices={}
    for k,v in generate(M,U,K):
        j=(180 if k==7 else N) if k<=15 else 0
        prices[str(k)]=F(sum(w*x for w,x in zip(weights[j:],v[j:])),S*S)
    # Integral A up to U <= 2pi+(4/pi)(1+log U), log U < 8.01
    assert sum(F(801,100)**i/factorial(i) for i in range(40))>U
    assert 2*Q+4/P*F(901,100)<18
    omitted=2*F(18**K,factorial(K))/(1-F(18,K+1))*sum(upper(weight(n)) for n in range(1,2*U+1))/S
    total=sum(prices.values())+omitted
    print('mid',ceil(total*10**8),'in 1e-8')
    if '--red' in sys.argv:assert total<F(1),'mid samples exceed 1'
    doc=dict(M=M,U=U,K=K,N=N,N7=180,prices={k:rat(x) for k,x in prices.items()},omitted=rat(omitted),total=rat(total))
    path=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(path.read_text())
