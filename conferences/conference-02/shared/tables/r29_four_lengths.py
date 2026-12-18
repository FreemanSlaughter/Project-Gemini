"""Paper 06, four lengths. Run python3 -I r29_four_lengths.py.
Adapted from r28_band.py and r28_signed.py with the two-mode coefficients.
The four-mode absolute sample remainders are inputs from r28_discrete.py.
"""
import sys,json
from fractions import Fraction as F
from math import comb,factorial,prod,isqrt
from pathlib import Path
assert __debug__
N,D,R=180,48,32
H=N+D+R
L=10**48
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
    return sum(F(c*4*i,4*i*i-j*j) for c,j in zip([1,-1],[1,3]))
def poisson():
    B=[0]+[weights(i)*L//1 for i in range(1,N+1)]
    keys=[(i-j,i+j,B[i]*B[j]*(1 if i==j else 2)) for i in range(1,N+1) for j in range(1,i+1)]
    acc={k:0 for k in [7,9,11,13]}
    for kind in (1,2):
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
            acc7=acc9=acc11=acc13=0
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
                    acc9+=w*v9
                    acc11+=w*v11
                    acc13+=w*v13
            for k,val in zip(acc,[acc7,acc9,acc11,acc13]):acc[k]+=t*val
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

# Signed integrals. Use the longer atan series above.
a,b=atan(5)
d,e=atan(239)
scale=10**25
p=F(int((16*a-4*e)*scale),scale)
q=p+F(1,scale)
assert p<16*a-4*e<16*b-4*d<q<F(22,7)
s=F(isqrt(2*scale**2),scale)
t=s+F(1,scale)
c=[1,-1]
K,MELLIN_N=36,80
cos=[1,1,-1,-1,-1,-1,1,1]
def mul(x,y):
    z=[a*b for a in x for b in y]
    return min(z),max(z)
def coeff(j):
    a=F(sum(co*(2*i+1)**j*cos[(2*i+1-2*j)%8] for i,co in enumerate(c)),2**(j+1)*factorial(j))
    return mul((s*p**j,t*q**j),(a,a))
def charge(m):
    # m=1,2 for k=3,5. Polynomial in pi^2 and log t.
    z=F((-1)**m,factorial(2*m+1))
    lo,hi=mul(coeff(0),mul((z,z),(p**(2*m),q**(2*m))))
    norm=0
    for j in range(1,K+1):
        h1=h2=h3=u=v=F()
        for n in range(MELLIN_N):
            w=F(1,j+n)
            h1+=w
            h2+=w*w
            h3+=w*w*w
            u+=w*h1/2**(j+n)
            v+=w*(h1**3+3*h1*h2+2*h3)/2**(j+n)
        l,r=coeff(j)
        norm+=max(abs(l),abs(r))
        term=(-u,-u) if m==1 else ((p*p*u-v)/6,(q*q*u-v)/6)
        low,up=mul((l,r),term)
        lo+=low
        hi+=up
    # Taylor remainder / t <= U. For fixed j the omitted n terms use
    # sum (n+1)^3 2^(-n), since beta log^3 <= 6(n+1)^3/(j+n).
    U=sum(abs(co)*(F(11,7)*(2*i+1))**(K+1) for i,co in enumerate(c))/(2**K*factorial(K+1))
    assert F(MELLIN_N+2,MELLIN_N+1)**3/2<F(2,3)
    err=3*U+9*norm*(MELLIN_N+1)**3/2**MELLIN_N
    return (lo-err)*10**8//1,-((-(hi+err)*10**8)//1)

def sine_product(k,f):
    # Dirichlet integrated sinc products. Tail decreases from j=1 onwards.
    lo,hi=f*p/4,f*q/4
    assert k*hi**2 < (k+2)*(k+3)
    h=[F(1)]+[F(0)]*13
    for _ in range(k):
        h=[sum(h[j-i]/(2*i+1) for i in range(j+1)) for j in range(len(h))]
    def part(v):
        return (2*v)**k/factorial(k)
    lower=upper=F(0)
    for j,r in enumerate(h):
        c=r/factorial(k+2*j-1)
        if j%2:
            lower-=part(hi)*hi**(2*j)*c
            if j<13:upper-=part(lo)*lo**(2*j)*c
        else:
            lower+=part(lo)*lo**(2*j)*c
            upper+=part(hi)*hi**(2*j)*c
    return lower,upper

def even(k):
    a,b=sine_product(k,1)
    c0,d0=sine_product(k,3)
    r=mul((a-d0,b-c0),(F((-1)**(k//2),2),)*2)
    return r[0]*10**8//1,-((-r[1]*10**8)//1)

def replay():
    assert (N,H,MELLIN_N)==(180,260,80)
    raw={k:even(k) for k in (2,4,6)}
    for k in (3,5):raw[k]=charge((k-1)//2)
    interval={k:[F(x,10**8) for x in pair] for k,pair in raw.items()}
    ref=[sum(interval[k][j] for k in range(2,6)) for j in (0,1)]
    signed=q/(2*s)-s-interval[3][0]-interval[5][0]
    six=4*interval[6][1]
    print(raw,ref,flush=True)
    assert F(70,100)<ref[0]<=ref[1]<F(71,100)
    assert signed<F(54,1000) and six<F(194,1000)
    assert p/t>F(2221,1000)
    assert all(abs(weights(i))<99 for i in range(1,N+1)) and 8*N//2<999
    for i in (1,2,3):
        x=4*i*i
        assert abs(21+F(288*(x-9),(x-49)*(x-25)))>=19
    acc=poisson()
    prices={k:price(k,v) for k,v in acc.items()}
    middle,far=F(175450632,10**8),F(35389779,10**8)
    absolute=sum(prices.values())+(middle+far)/19
    assert absolute<F(366,1000)
    threshold=F(119 if '--red' in sys.argv else 118,100)
    margin=F(2221,1000)-threshold-F(194,1000)-2*F(420,1000)-F(1,100000)
    assert margin>F(6,1000),'1.19 fails the margin'
    doc=dict(signed_lengths={str(k):list(map(rat,v)) for k,v in interval.items()},
             reference=list(map(rat,ref)),seven_up_signed=rat(signed),six_cost=rat(six),
             band={str(k):rat(v) for k,v in prices.items()},four_mode_inputs=list(map(rat,(middle,far))),
             seven_up_absolute=rat(absolute),threshold=rat(threshold),margin=rat(margin))
    path=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(path.read_text())
    print('PASS',margin)

if __name__=='__main__':replay()
