"""One cell with macro mergers. Exact rational log and quartic certificates."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
if not __debug__:raise RuntimeError('assertions required')
def rat(q):return dict(num=q.numerator,den=q.denominator)
def log(x):
    if x<1:
        l,h=log(1/x)
        return -h,-l
    t=(x-1)/(x+1)
    z=2*sum(t**(2*i+1)/(2*i+1)for i in range(18))
    return z,z+2*t**37/(37*(1-t*t))
a=Q('0.24175');e=Q('0.0578');p=Q('0.26125')
q=Q('0.078256');u=Q('0.435183');b=e+Q(1,2)
assert e<q<p*(a+e) and 1-2*p==Q(191,400)
slope=2*b/(1+2*u)-2*a/(1-u*u)
L=a*log((1-u)/(1+u))[1]+b*log(1+2*u)[1]+abs(slope)
G=e*log(2*q/e)[0]+(q-e)*log(q/(q-e))[0]+b*log(b/(b-e))[0]-(a+e)*log((a+e)/a)[1]+e*log((b-e)/a)[0]
print('rates x 1e7',L*10**7//1,G*10**7//1)
assert L<Q(123816,10**6)<Q(123828,10**6)<G
# r27_sharedfreq.py prices, with chamber 8 charged at 9.
idx=[0,1,2,3,4,5,9,10,11]
W=[474709,6586553,471619,12962441,40044630,321801,35378503,82960171,9036577]
H3=[39,51,29,39,51,69,45,59,93]
M=[25,41,15,29,31,31,33,49,31]
A=[167332504,181965259,154514924,155376629,210737803,222792915,160696071,157970378,222792915]
B=[67332504,110863715,54514924,55376629,144058159,122792915,60696071,68320305,122792915]
S=10**8;F=28120902
assert all(x+y>=S for x,y in zip(A,B))
tails=351*1414+2561
budget=737206463
def price(f,N):
    fixed=Q(sum(w*(x+y-S) for x,y,w in zip(A,B,W)),S)+Q(W[7]*6651*f,S*881)
    # On [l/D,r/D], the kth degree-4 control for t is ((4-k)l+kr)/(4D),
    # and the one for t^4 is l^(4-k)*r^k/D^4.
    D=400*N; den=4*D**4;peak=0
    for n in range(N):
        l=191*N+209*n;r=l+209
        for k in range(5):
            t=((4-k)*l+k*r)*D**3
            t4=4*l**(4-k)*r**k
            value=0
            for i in range(9):
                h=881*(S*den-A[i]*t+B[i]*t4)
                g=f*den if i==7 else 0
                value+=W[i]*max(0,H3[i]*(h-881*g),3*M[i]*(57*g-h))
            peak=max(peak,value)
    residual=Q(peak,3*881*S*den)
    return fixed,residual,fixed+residual+tails
def ceil(x):return -((-x)//1)
for N in [8,16,32,64,128,256]:
    fixed,res,bound=price(F,N)
    print(N,ceil(fixed),ceil(res),ceil(bound))
    if ceil(bound)<budget:break
assert N==32 and ceil(fixed)==477063727 and ceil(res)==259536094 and ceil(bound)<budget
old=price(0,N)[2]
assert old>budget
if '--red' in sys.argv:assert old<budget,'removing the cell 10 multiplier loses the certificate'
if '--red-rate' in sys.argv:assert G>L+Q(1,10000),'gain margin smaller than 1/10000'
print('unpriced',ceil(old))
doc=dict(scope='R27 tower and R26 fixed prices. Only chamber 10 uses macro mergers.',
         idx=idx,W=W,H3=H3,M=M,A=A,B=B,scale=S,factor=F,N=N,
         rate={k:rat(t) for k,t in zip('a e delta q u loss gain'.split(),[a,e,p,q,u,L,G])},
         prices={k:rat(t/10**12) for k,t in zip('fixed peak total old'.split(),[fixed,res,bound,old])},
         budget=rat(Q(budget,10**12)),tails=rat(Q(tails,10**12)))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
