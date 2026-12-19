"""Finite base of the infinite Poisson coupling. Units exp(-2*m)."""
from math import factorial
from sympy import Matrix, Rational as Q

def solve(i):
    m=Q(20,i)
    z=sum(m**k/factorial(k) for k in range(31))
    dz=2*m**31/factorial(31)
    p=lambda k:(2*m)**k/factorial(k)
    y=lambda k:z*m**k/factorial(k)
    dy=lambda k:dz*m**k/factorial(k)
    assert p(19)+2*p(20)+p(21)<2*y(10) and 2*(z+dz)<1024
    lo={k:0 for k in range(24,48)}
    hi={k:p(k) for k in range(24,48)}
    def bal(B,k):return B[2*k-1]+2*B[2*k]+B[2*k+1]
    for k in reversed(range(10,24)):
        lo[k]=p(k)-2*(y(k)+dy(k))+bal(lo,k)
        hi[k]=p(k)-2*y(k)+bal(hi,k)
    lo[3]=hi[3]=p(3)
    keys=[(x,j) for x in range(4,10) for j in range(3)]
    A=[]; l=[]; h=[]
    for k in range(4,10):
        A.append([int(x==k) for x,j in keys])
        l.append(p(k)); h.append(p(k))
    for k in range(2,10):
        A.append([int(j==0 and x==k)+int(j==1 and x==k+1)+int(j==2)*max(0,2-abs(x-2*k)) for x,j in keys])
        fixed=lambda B:sum(B[j]*(2-abs(j-2*k)) for j in range(2*k-1,2*k+2) if j<4 or j>=10)
        l.append(2*y(k)-fixed(hi))
        h.append(2*(y(k)+dy(k))-fixed(lo))
    tie=[0,1,3,6,12] if i==6 else [1,4,13,15,16]
    for k in tie[1:]:
        A.append([int(j==k)-int(j==tie[0]) for j in range(18)])
        l.append(0); h.append(0)
    V=Matrix(A).inv()
    low=min(sum(v*(a if v>=0 else b) for v,a,b in zip(row,l,h)) for row in V.tolist())
    assert low>Q(1,16)
    # 2*Pr(Y<=1)-Pr(X<=2)-Pr(X<=3)
    H=sum(p(k) for k in range(3))*2+p(3)
    print(i, 'variables',len(A),'scaled minimum above',float(low)-1e-7)
    return 2*(1+m)/(z+dz)-H/z**2,2*(1+m)/z-H/(z+dz)**2

bounds=[solve(i) for i in range(6,10)]
L,U=[sum(w*b[j] for b,w in zip(bounds,[1287,1617,2002,2457]))/7363 for j in range(2)]
assert Q(1770533,10**7)<L<=U<Q(1770535,10**7)
print(float(L),float(U))
