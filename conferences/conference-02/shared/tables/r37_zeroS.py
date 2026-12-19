"""Positive contrast lift of the R37 I1 018 exact coupling."""
from fractions import Fraction as F
def gain(i, p, m, z, dz, V, l, h):
    def dot(row):
        return sum(x*(a if x>=0 else b) for x,a,b in zip(row,l,h))
    credit=0
    for k in range(4,10):
        j=(k-4)*3
        assert dot(V[j+2,:]-V[j,:])>0
        credit+=4*(k*k//4)*dot(V[j,:])+(4*k-12)*dot(V[j+1,:])
    loss=4*(p(2)+p(6)+p(10)/(1-2*m/11))
    assert credit-loss>F(13,5)*(z+dz)**2
    print(i,'S above',float((credit-loss)/(z+dz)**2)-1.e-6)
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
    gain(i,p,m,z,dz,V,l,h)
    # 2*Pr(Y<=1)-Pr(X<=2)-Pr(X<=3)
    H=sum(p(k) for k in range(3))*2+p(3)
    print(i, 'variables',len(A),'scaled minimum above',float(low)-1e-7)
    return 2*(1+m)/(z+dz)-H/z**2,2*(1+m)/z-H/(z+dz)**2

bounds=[solve(i) for i in range(6,10)]
L,U=[sum(w*b[j] for b,w in zip(bounds,[1287,1617,2002,2457]))/7363 for j in range(2)]
assert Q(1770533,10**7)<L<=U<Q(1770535,10**7)
print(float(L),float(U))

def sampled():
    import json
    from pathlib import Path
    path=Path(__file__).resolve().with_name('r37_repairings.json')
    def moment(h):
        return sum(j*j*v for j,v in enumerate(h))
    for tag,rows in json.loads(path.read_text()).items():
        p3=p4=B=inside=0
        for i,w in zip(range(6,10),[1287,1617,2002,2457]):
            y,z,x=rows[str(i)]['hist']
            c=rows[str(i)]['attains']
            n=sum(x)
            r=F(w,n*7363)
            p3+=sum(x[:4])*r
            p4+=sum(x[:5])*r
            inside+=sum(x[7:11])*r
            B+=(2*(moment(y)+moment(z))-moment(x))*r
            def count(k,f):
                return sum(v for a,b,v in c if a+b==k and f(a,b))
            def pairs(k):
                return min(count(k,lambda a,b:min(a,b)==0),count(k,lambda a,b:abs(a-b)<=1))
            gain=sum(4*(k*k//4)*pairs(k) for k in range(4,len(x)))-4*sum(x[2::4])
            assert 2*gain>3*n and sum(a*b*v for a,b,v in c)>0
        t10=(p3+B/20-F('0.309497'))/F('4.770')
        t9=(p4+F('0.053124')*B-F('0.65989'))/F('5.099')
        print(tag, 'p3 p4 B inside T10 T9', *(float(v) for v in [p3,p4,B,inside,t10,t9]))
sampled()
