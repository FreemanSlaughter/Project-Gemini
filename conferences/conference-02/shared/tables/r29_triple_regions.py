"""Strict signs for the three-share kernel, DMS-2026-06 Appendix A.
--red asserts negativity throughout the early strip, --red-threshold
moves the lower critical-v bracket to the upper endpoint.
"""
from fractions import Fraction as Q
from math import comb,lcm
from collections import defaultdict
from pathlib import Path
from functools import lru_cache
import json,sys
if not __debug__: raise RuntimeError('Use assertions')

def rat(t):return dict(num=t.numerator,den=t.denominator)
def clean(p):return {k:v for k,v in p.items() if v}
def derivative(p,axis):
    return {(i-(axis==0),j-(axis==1)):c*(i,j)[axis] for (i,j),c in p.items() if (i,j)[axis]}
def evaluate(p,x,y):
    return sum(c*x**i*y**j for (i,j),c in p.items())

# multiply 1-g(x)-g(y)+g(x+y) by scale (1+z^2)^7 (1+w^2)^7
def expand(f):
    for i in range(2*f+1):
        for k in range(8-f):
            yield i+2*k,i,comb(2*f,i)*comb(7-f,k)
def generate(coeff,scale):
    A=defaultdict(int)
    slope=defaultdict(int)
    for f,c,C,S in zip([1,3,5,7],coeff,[1,-1,-1,1],[1,1,-1,-1]):
        a=[C,S,-C,-S]
        for x,i,u in expand(f):
            for y,j,v in expand(f):A[x,y]+=c*a[(i+j)%4]*u*v
            for y,j,v in expand(0):
                A[x,y]-=c*a[i%4]*u*v
                A[y,x]-=c*a[i%4]*u*v
        # 2*scale times p'(a)/pi in the variable r=sin(pi a/4)/sqrt(2)
        for j in range(1,f+1,2):
            for k in range((f-j)//2+1):
                slope[j+2*k,0]+=-c*f*comb(f,j)*(-2)**((j-1)//2+k)*comb((f-j)//2,k)
    for x,i,u in expand(0):
        for y,j,v in expand(0): A[x,y]+=scale*u*v
    A=clean(A)
    assert all(i*j>0 and A[j,i]==c for (i,j),c in A.items())
    # divide by zw, t=z+w, v=zw/t^2. Pair i>j with j<i by Newton recursion.
    H=[[2],[1]]
    for r in range(2,15):
        L=H[-1]+[0]
        for i,x in enumerate(H[-2]):L[i+1]-=x
        H.append(L)
    P=defaultdict(int)
    for (i,j),c in A.items():
        if i<j:continue
        for k,u in enumerate(H[i-j] if i>j else [1]):P[i+j-2,j-1+k]+=c*u
    P=clean(P)
    assert P[0,0]==-40
    for z,w in [(Q(1,8),Q(1,16)),(Q(3,16),Q(3,16))]:
        assert evaluate(A,z,w)==z*w*evaluate(P,z+w,z*w/(z+w)**2)

    return P,clean(slope)

@lru_cache(None)
def trans(n,a,b):
    # y=a+(b-a)X/(1+X), clear common denominator times (1+X)^n
    d=lcm(a.denominator,b.denominator)
    x,y=int(a*d),int(b*d)
    rows=[]
    for i in range(n+1):
        row=[0]*(n+1)
        for j in range(i+1):
            v=comb(i,j)*x**(i-j)*y**j*d**(n-i)
            for k in range(n-i+1):row[j+k]+=v*comb(n-i,k)
        rows.append(row)
    return rows,d**n

def lower(p,a,b,c,d):
    n,m=(max(k[i] for k in p) for i in range(2))
    T,t=trans(n,a,b)
    U,u=trans(m,c,d)
    S=[[0]*(m+1) for _ in range(n+1)]
    for (i,j),coef in p.items():
        for l,x in enumerate(T[i]):S[l][j]+=x*coef
    return min(Q(sum(j*k[h] for j,k in zip(row,U)),comb(n,l)*comb(m,h)*t*u)
               for l,row in enumerate(S) for h in range(m+1))
rows=[]
def test(name,p,sgn,a,b,c=0,d=250):
    bounds=[Q(x,1000) for x in (a,b,c,d)]
    r=lower({k:sgn*v for k,v in p.items()},*bounds)
    print(name, "PASS" if r>0 else "FAIL")
    rows.append(dict(name=name,sign=sgn,rectangle=list(map(rat,bounds)),lower=rat(r)))
    assert r>0,name

P,R=generate([19,-21,4,-2],34)
test('slope increasing',derivative(R,0),1,0,170,0,0)
S={k:3*v for k,v in R.items()}
S[0,0]=-68
test('slope above one',S,1,170,500,0,0)
test('initial',P,-1,0,40)
test('side',P,-1,40,100,0,250 if '--red' in sys.argv else 0)
test('equalizing',derivative(P,1),1,40,100)
test('concavity',derivative(derivative(P,0),0),-1,40,100)
test('peak',P,1,65,65,250,250)
test('middle',P,-1,100,250)
test('ascent',derivative(P,0),1,250,300)
test('last',P,1,300,415)
assert evaluate(P,Q(96,1000),Q(1,4))>0>evaluate(P,Q(98,1000),Q(1,4))
a,b=Q(48,1000),Q(49,1000)
u0=4*(a-a**3/3)/Q(22,7)
u1=4*b/Q(314,100)
assert Q(1,17)<u0<u1<Q(1,16)
# Critical v, using a tangent line at T. By concavity the displacement is <= 1/25.
T=Q(609023127,10**10)
V0=Q(1717558,10**8)
V1=Q(1717559,10**8)
assert Q(60,1000)<=T<=Q(80,1000)
if '--red-threshold' in sys.argv:V0=V1
upper=evaluate(P,T,V0)+abs(evaluate(derivative(P,0),T,V0))/25
low=evaluate(P,T,V1)
assert upper<0<low,'transition bracket'
def record(p):
    return [[i,j,c] for (i,j),c in sorted(p.items())]
poly4=record(P)
P,R=generate([1,-1],2)
test('two low',P,-1,0,290)
test('two rising',derivative(P,0),1,290,320)
test('two high',P,1,320,415)
test('two slope',R,1,300,500,0,0)
assert lower(R,Q(3,10),Q(1,2),0,0)>=1
assert (Q(22,7)**2)*Q(99,70)/8<Q(7,4)
assert Q(7,4)*Q(3,5)*(1-Q(9,20)**2/3)<1
assert Q(9,20)-Q(9,20)**3/6>Q(3,10)*Q(99,70)
assert Q(99,70)**2>2
assert (1+Q(32,100)/(1-Q(32,100)**2/4))**2<2<(1+Q(415,1000))**2
data=dict(variables=['t','v'],four=poly4,two=record(P),checks=rows,
          diagonal_exit=[rat(u0),rat(u1)],
          threshold=dict(t=rat(T),v_lo=rat(V0),v_hi=rat(V1),
                         upper=rat(upper),lower=rat(low)))
dst=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:dst.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(dst.read_text())==data
print('PASS',len(rows),'signs and threshold')
