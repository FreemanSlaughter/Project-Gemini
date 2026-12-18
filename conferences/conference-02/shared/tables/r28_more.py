"""Integer Poisson-Bromwich sum for sampled harmonics. See r28_discrete.md."""
import sys,json
from fractions import Fraction as F
from math import comb,factorial,prod,isqrt
from pathlib import Path
assert __debug__
N,D,R=244,48,32
H=N+D+R
L=10**52
I=10**60
def atan(x):
    a=sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(54))
    return a,a+F(1,109*x**109)
a,b=atan(5)
d,e=atan(239)
p0=(16*a-4*e)*I//1
assert p0+1>(16*b-4*d)*I
P,Q=F(p0,I),F(p0+1,I)
def logsmall(n,d):
    # 1 <= n/d <= 2
    assert d<=n<=2*d
    x,y=n-d,n+d
    return 2*sum((I*x**j)//(j*y**j) for j in range(1,134,2))
log2=logsmall(2,1)
def log(n):
    k=n.bit_length()-1
    return k*log2+logsmall(n,2**k)
def arg(b):
    # atan(b/2) in [0,pi/2]
    if b>4:return p0//2-atansmall(2,b)
    if b>1:return p0//4+atansmall(b-2,b+2)
    return atansmall(b,2)
def atansmall(x,y):
    assert 0<=2*x<=y
    return sum((-1)**j*(I*x**(2*j+1)//((2*j+1)*y**(2*j+1))) for j in range(105))
def entry(b,kind):
    if kind==1:
        real=(log(4+b*b)-2*log2)//2
        im=arg(b)
        return ((2*real-b*im)*L//(2*I),(b*real+2*im)*L//(2*I))
    # 2 sqrt(1.5 + ib/2)
    r=isqrt((9+b*b)*I**2)
    return (isqrt((r+3*I)*L**2//I),isqrt((r-3*I)*L**2//I))
def weights(i):
    return sum(F(c*4*i,4*i*i-j*j) for c,j in zip([19,-21,4,-2],[1,3,5,7]))
def poisson():
    B=[0]+[weights(i)*L//1 for i in range(1,N+1)]
    keys=[(i-j,i+j,B[i]*B[j]*(1 if i==j else 2)) for i in range(1,N+1) for j in range(1,i+1)]
    acc={k:0 for k in [9,11,13,15]}
    for kind in (2,):
        vals=[entry(b,kind) for b in range(2*(H+N)+1)]
        def field(b):
            x,y=vals[abs(b)]
            return x,y if b>=0 else -y
        for n in range(H+1):
            v=[]
            for j in range(2*N+1):
                x,y=field(2*n+j)
                r,s=field(2*n-j)
                v.append((x+r,y+s))
            t=(1 if n==0 else 2*(-1)**n)*sum(comb(R,j) for j in range(max(n-N-D,0),R+1))
            acc9=acc11=acc13=acc15=0
            for i,j,w in keys:
                a,b=v[i]
                x,y=v[j]
                if kind==1:x,y=a-x,b-y
                else:x,y=x-a,y-b
                x2=x*x; y2=y*y
                z=x2-y2
                mag=x2+y2
                # Re(z^(k+2)) = 2 Re(z^2) Re(z^k) - |z|^4 Re(z^(k-2))
                u=x*(x2-3*y2)
                m=mag*mag
                h=2*z
                r=h*u-m*x
                s=h*r-m*u
                if kind==1:
                    acc7+=w*s
                else:
                    v9=h*s-m*r
                    v11=h*v9-m*s
                    v13=h*v11-m*v9
                    acc15+=w*(h*v13-m*v11)
                    acc9+=w*v9
                    acc11+=w*v11
                    acc13+=w*v13
            for k,val in zip(acc,[acc9,acc11,acc13,acc15]):acc[k]+=t*val
            if n%40==0:print('node',kind,n,flush=True)
    return acc
def expup(x):
    return sum(x**i/factorial(i) for i in range(40))+2*x**40/factorial(40)
def rat(q):return dict(num=q.numerator,den=q.denominator)
def price(k,acc):
    a=F(1) if k==7 else F(3,2)
    m=(k-1)//2
    iw=F(1,factorial(k-1)) if k==7 else (2*Q)**m/prod(range(1,k,2))
    T=F(acc,L**(k+2)*2**R)
    assert T>0
    # Bound scaled entry by 1000, weight by 100, each error by 10/L.
    err=(2*H+1)*N**2*(k+2)*F(10,L)*100**2*1000**(k-1)
    # M/pi <= 4uv (a=1), 2uv (a=3/2) divided by (n-N)^a
    W=sum(abs(weights(i))*F(i,2)**k for i in range(1,N+1))
    tail=2*W**2*(4 if k==7 else 2)**k*prod(a*k+r for r in range(R))/2**R
    power=a*k+R-1
    tail/=power*D**(power.numerator//power.denominator)
    fac=expup(Q*a)*Q**(k-2)*iw/(2*factorial(k)**2)
    def root(q):return isqrt(q.numerator*10**16//q.denominator)+1
    print(k,[root(fac*t) for t in (T,err,tail,T+err+tail)])
    return F(root(fac*(T+err+tail)),10**8)
if __name__=='__main__':
    acc=poisson()
    assert all(abs(weights(i))<99 for i in range(1,N+1)) and 8*N//2<999
    charges={str(k):rat(price(k,x)) for k,x in acc.items()}
    total=sum(F(v['num'],v['den']) for v in charges.values())
    print('low',total)
    if '--red' in sys.argv:assert total<F(2),'extended harmonics cost above 2'
    doc=dict(freq=N,order=R,buffer=D,acc=acc,charges=charges,total=rat(total))
    doc['acc']={str(k):v for k,v in acc.items()}
    path=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(path.read_text())
