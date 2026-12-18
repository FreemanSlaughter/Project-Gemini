"""Exact five-mode projected converse. See r32_bins.md for the analytic proof."""
from itertools import groupby,product
from math import factorial as fac,prod,comb,lcm,isqrt
from functools import lru_cache as cache0
from fractions import Fraction as F
from pathlib import Path
import sys,json
cache=cache0(None)
N=24
m=6
T=10**34
D=9*(2*m-2)
L=lcm(*range(1,D+65))
def partitions(k,n,lo=0):
 if k==1:
    if n>=lo:yield (n,)
    return
 for a in range(lo,n//k+1):
    for b in partitions(k-1,n-a,a):yield (a,)+b
def cuts(A):
 B=[(a,len(list(g))) for a,g in groupby(A)]
 for n in product(*(range(r+1) for a,r in B)):
    if sum(n)>len(A)//2:continue
    yield (tuple(a for (a,r),i in zip(B,n) for _ in range(i)),tuple(a for (a,r),i in zip(B,n) for _ in range(r-i)),prod(comb(r,i) for (a,r),i in zip(B,n)))
def mul(A,B):
 C=[0]*(len(A)+len(B)-1)
 for i,a in enumerate(A):
    for j,b in enumerate(B):C[i+j]+=a*b
 return C
@cache
def axis(b):
 if b==0:
    Q=[sum((2*j+1)*(-1)**i*comb(j,i)*comb(j+i,i) for j in range(i,m)) for i in range(m)]
    assert Q[0]==m*m
    return [-a for a in mul(Q,Q)[1:]],m**4
 # ((2b+1)^4 - (2z-1)^4)/(z+b)
 h=2*b+1
 return [2*(h**3+h*h+h+1),-4*(h*h+2*h+3),8*(h+3),-16],h**4
def shift(A,x):
 return [sum(a*comb(j,i)*x**(j-i) for j,a in enumerate(A) if j>=i) for i in range(len(A))]
@cache
def spl(A):
 # array of knots with truncated exponential-generating coefficients and denominator
 if not A:return ([[1]],1)
 H,e=spl(A[:-1])
 P,d=axis(A[-1])
 Q=shift(P,1)
 R=[[0]+[a*fac(i)*s for i,a in enumerate(X)] for s,X in ((1,P),(-1,Q))]
 B=[[0]*(len(H[0])+len(P)) for j in range(len(H)+1)]
 for j,Z in enumerate(H):
    for u in (0,1):
        Y=mul(Z,R[u])
        for i,y in enumerate(Y):B[j+u][i]+=y
 return B,e*d
@cache
def piece(A,j,rev):
 H,d=spl(A)
 n=len(H[0])-2
 S=[0]*(n+1)
 for i in range(j+1):
    z=shift([a*(fac(n)//fac(t)) for t,a in enumerate(H[i][1:])],j-i+int(rev))
    for t,v in enumerate(z):S[t]+= -v if rev and t%2 else v
 return S,d*fac(n)
@cache
def taylor():
 # Machin
 def atan(b):return sum(F((-1)**i,b**(2*i+1)*(2*i+1)) for i in range(40))
 p=16*atan(5)-4*atan(239)
 assert 20*F(1,5**81)<F(1,10**50)
 p=F(p*10**49//1,10**49)
 assert F(8**61,fac(61))<F(1,10**27)
 return [[(F((-1)**(i//2),fac(i))*(p*f/(2*N))**i * 10**130)//1 if i%2==0 else 0 for i in range(61)] for f in (1,3,5,7,9)]
@cache
def profile(j):
 s=1 if 2*j<N else -1
 H=[]
 for V in taylor():
    Z=shift(V,N//2-j)
    H.append([s*(-1)**i*(v*T//10**130) for i,v in enumerate(Z)])
 return [[x-y for x,y in zip(P,H[0])] for P in H[1:]]
@cache
def hilbert(j):
 return [[sum(a*(L//(i+t+1)) for i,a in enumerate(P)) for t in range(D)] for P in profile(j)]
@cache
def left(A,j):
 X,d=piece(A,j,False)
 Y=hilbert(sum(A)+j)
 n=(9-len(A))*(2*m-2)
 return [[sum(a*b for a,b in zip(X,Z[i:])) for i in range(n)] for Z in Y],d
def cell(A):
 k=len(A)
 r=N-sum(A)
 mult=prod(fac(len(list(g))) for a,g in groupby(A))
 total=[0]*4
 for B,C,w in cuts(A):
    s=N*w*(-1)**len(B)
    if not B:
        X,d=piece(C,r-1,True)
        for i,P in enumerate(profile(0)):total[i]+=s*X[0]*P[0]//(d*mult)
        continue
    for j in range(max(0,r-len(C)),min(len(B),r)):
        Z,d=left(B,j)
        X,e=piece(C,r-1-j,True)
        den=L*d*e*mult
        for i,Y in enumerate(Z):total[i]+=s*sum(x*y for x,y in zip(X,Y))//den
 return total
def bounds():
    assert __debug__
    from math import comb
    P,d=axis(0)
    beta=[sum(F(a*comb(j,i),comb(16,i)*d) for i,a in enumerate(P) if i<=j) for j in range(17)]
    assert 0 < min(beta) <= max(beta) == 35
    for b in range(1,N):
        P,d=axis(b)
        assert mul(P,[b,1])==[d-1,8,-24,32,-16],f'bin {b}: wrong reciprocal'
    assert 35+sum(F(1,b) for b in range(1,N))<40
    error=F(8**61,fac(61))+F(61*12**60,10**130)+F(61,T)+F(10,10**49)
    assert 2*error<F(1,10**27)
    mass=sum(F(N*35*40**(k-1)*2**(k-1),fac(k)) for k in (3,5,7,9))
    assert mass*F(1,10**27)+F(10**4*256*4,T)<F(1,10**14)
    return beta
def det(X):
    if not X:return (1,1)
    l=h=0
    for j,(a,b) in enumerate(X[0]):
        u,v=det([r[:j]+r[j+1:] for r in X[1:]])
        vals=[(-1)**j*x*y for x in (u,v) for y in (a,b)]
        l+=min(vals)
        h+=max(vals)
    return l,h
def rat(x):return dict(num=x.numerator,den=x.denominator)
def enc(r):return list(map(rat,r))
def verify(totals,counts):
    # Bound the four exact right sides using the same Machin series.
    pi=sum(F((-1)**j,2*j+1)*(F(16,5**(2*j+1))-F(4,239**(2*j+1))) for j in range(40))
    q=isqrt(2*10**80)
    rhs=[int(pi*F(q,10**40)*z*T/8) for z in (-2,6,8,-8)]
    S=10**13
    def box(v):return (v*S//T-1, v*S//T+2)
    rows=[[box(col[i]) for col in totals+[rhs]] for i in range(4)]
    den=det([r[:-1] for r in rows])
    assert den[0]*den[1]>0
    nums=[det([[r[4] if j==k else r[j] for j in range(4)] for r in rows]) for k in range(4)]
    heights=[]
    for n in nums:
        ends=[F(x,y) for x in n for y in den]
        heights.append((F(min(ends)*10**8//1,10**8),F(-(-max(ends)*10**8//1),10**8)))
    print('counts',counts,'heights in 1e-8',[(int(x*10**8),int(y*10**8)) for x,y in heights],flush=True)
    cap=F(2946125 if "--red" in sys.argv else 2946126,10**6)
    assert all(0<x<=y<cap for x,y in heights),f'first height {heights[0][0]}..{heights[0][1]}, required all below {cap}'
    return dict(counts=counts,scale=S,scaled_rows=rows,scaled_determinant=den,scaled_numerators=nums,heights=[enc(h) for h in heights],cap=rat(cap))

MASK=int(
    "0x2e002330021c3604184e5dd04ccbc4cd8e4ad6d6fd55af5e0008cc004386c0106139774182665e266c"
    "22e399b5b5b9585b844a7ed134e5c000864d8008309cb9a10609917899b0260171ccd8d8cc05272a1bb0"
    "cd6ed6d557b66dbbed6bae2e0004184e5cd010609917899b0604c02e399b1b19802e02b3970dd866b729"
    "70dcd5d777b66dbcdad145e9a975eeaad7af2e0004182645e266c20c09845c7336363302600b808ce5c3"
    "7619adc0119c21c3735f1dded9b6f0a13a334cac4cde92975e1c95adadfaab5ebcf6efbe7c3e0010604c"
    "22e199b1b198302600b808cc5c36619adc00b8023384386e6be3bbdb36de021d370109c39a6dea66f494"
    "baf0666dea77d725eb7bfebbdfaf3ffdbfddeffb77df3e3edcfbe3e1f0020c09822e0233170d984ca702"
    "6005c0119821c3735f1dded9b6f0023380870dc0c270e6997899bd256ebc10613973c0332f13b6392b49"
    "5bf556bd780030a0754e7c384bc11cff2679f3e1afaeff6efbf7dbdf7c7c3f773c78781e001813022e00"
    "8cc10e1b1afaeef6cdb780170023300870dc0c272e6997899bd256ebc00870dc1061397340332f133639"
    "2b5b5bf556bd780c0322fb3be0171adfdde7cbeeff73dff6efbf3e005672fbbfdcf7ed7d77fb77dfbede"
    "fbe3e1fffffffffffbe7ffef8f0f07fff9e3c1e01807ff7f9fa3d883fe7fa3dcc3c860fef63c7903cc20"
    "7a0a20162081058c10707feff9fe8f7b1f2183fe8fef63cf906cc207bef90f67460ec4103ba1d880b630"
    "418a21060f0fffcffa3fbd8f3e43a3081ff7b1efbe43d9d183b1060fefe7461ba1d880b63041f190290c"
    "02984183859861c3e1fffe8ffbd8f7df21fce8c1d88307ffef90fdfce8c3743b1014c6083ff3f43b107b"
    "98390c03984183f8f20798411b30c387824618787c3fffef63ffef90fdfce8c3743b101c86081ffefe74"
    "61fe7e8f620f73072180f308103ff67b98790c1e3c81e61006cc3060f282880488204123043c3e04463c"
    "7c7f9fffffdf21ffdfce8c3fcfd1ec41ee60e4301e610207fbfcfd1ec41fe8f730f2183c7903cc200910"
    "60c1ffbd8f1e40f3081282880488204123041c1e00000000020418001070f0f801861c3f3feff8000819"
    "e00c273c09cf9e00230273e0639e3c00679e1c0c000200c273c0118139f033cf1e00027031cf00679e1c"
    "009c71c1c0400006008c09cf8004e0679e00cf3c380040c700cf3c0273c7070008e70e06000000046001"
    "3819e780206784679e0139e383800180678138e38011ce1c0c000ce3830000000fff3878f84e00fffcf0"
    "e1f00c00",16)
def run():
    if not __debug__:raise RuntimeError('assertions required')
    beta=bounds()
    totals=[[0]*4 for _ in range(4)]
    counts={}
    index=0
    controls=[(0,9,14),(3,3,17),(1,2,19)]
    for k in (3,5,7,9):
        active=0
        for r in range(1,k):
            for A in partitions(k,N-r):
                bit=MASK>>index&1
                index+=1
                if A in controls:
                    assert not bit
                    j=1+controls.index(A)
                elif bit:
                    j=0
                    active+=1
                else:continue
                for i,x in enumerate(cell(A)):totals[j][i]+=x
        counts[str(k)]=active
        print('length',k,'active',active,flush=True)
    assert index==7424 and MASK>>index==0
    doc=verify(totals,counts)
    doc.update(mask=hex(MASK),controls=controls,bernstein=enc(beta),tier="Elementary analysis and integer arithmetic",framework="Projected odd simplex only, no extra marks or shift-two assertion")
    f=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=2)+'\n')
    assert json.loads(f.read_text())==json.loads(json.dumps(doc))
    print('PASS')
if __name__=='__main__':run()
