"""Span 74 certificate. Python standard library, integer and rational arithmetic."""
import sys, json
from math import comb
from fractions import Fraction as F
if not __debug__: raise RuntimeError("enable assertions")
def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
def logbr(x):
    z=(x-1)/(x+1)
    lo=sum(2*z**j/j for j in range(1,96,2))
    return lo,lo+2*z**97/(97*(1-z*z))
l,u=logbr(F(2))
L,U=logbr(F(17,16))
L+=4*l
U+=4*u

# Bernstein bounds after affine substitution r=a+(b-a)x
def positive(p,a=F(0),b=F(1),depth=12):
    d=len(p)-1
    q=[(b-a)**k*sum(p[j]*comb(j,k)*a**(j-k) for j in range(k,d+1)) for k in range(d+1)]
    z=min(sum(q[k]*F(comb(i,k),comb(d,k)) for k in range(i+1)) for i in range(d+1))
    if z>0: return 1,z
    assert depth>0,(a,b,z)
    m=(a+b)/2
    i,s=positive(p,a,m,depth-1)
    j,t=positive(p,m,b,depth-1)
    return i+j,min(s,t)
# Bivariate polynomials with indices (power of r, power of v)
def prod(p,q):
    t={}
    for (a,b),x in p.items():
        for (c,d),y in q.items():
            t[a+c,b+d]=t.get((a+c,b+d),0)+x*y
    return t
def majorant(coeffs):
    # p(S) with denominator 10^8, S=(-1+17r+v-rv)/16
    S16={(0,0):-1,(1,0):17,(0,1):1,(1,1):-1}
    p={}
    for i,x in enumerate(reversed(coeffs)):
        p=prod(p,S16)
        p[0,0]=p.get((0,0),0)+x*16**i
    u=prod(prod(p,{(0,0):17,(0,1):-1}),{(0,1):1,(1,1):-1,(0,0):-1})
    den=10**8*16**5
    # 17/16 integral from 1 to 17 of sum (-u)^j/v^(j+1), last term doubled
    g={(0,0):1}
    poly=[F(0)]*31
    for j in range(7):
        for (i,m),x in g.items():
            c=F(17*(-1)**j*x*(2 if j==6 else 1),16*den**j)
            I=(F(17)**(m-j)-1)/(m-j) if m!=j else (U if c>0 else L)
            poly[i]+=c*I
        g=prod(g,u)
    return poly

rows=[
(186,[30604854,-205637337,529005148,-599549604,256405460]),
(318,[51057492,-343083604,883280483,-1001897512,428950949]),
(555,[81659135,-550156949,1423237237,-1621706686,698016606])]
out=[]
a=F(0)
for count,co in rows:
    b=F(count,100000)
    c=[F(x,10**8) for x in co]
    # u/v >= -1/2 follows from p >= -1/2 and S*p <= 1/2
    guard=[positive([c[0]+F(1,2)]+c[1:]),positive([F(1,2)]+[-x for x in c])]
    P=majorant(co)
    # subtract 1/10000 for a uniform strict margin
    target=3-a-F(1,10000)
    D=[target-(1+a)*P[0]]+[-(1+a)*x for x in P[1:]]
    low=[x-y+b*z for x,y,z in zip(D+[0],[0]+D,[0]+P)]
    high=[x+25*b*y for x,y in zip(D,P)]
    cut=F(25,26)
    bounds=guard+[positive(low,F(0),cut),positive(high,cut)]
    out.append(dict(a=rat(a),b=rat(b),quartic=[rat(x) for x in c],
               pieces=[i for i,x in bounds],lower=[rat(x) for i,x in bounds]))
    a+=b
assert a==F(1059,100000) and 1-25*a>0 and (1+a)*(1+F(64,15)*u)<4
P=[2,3,5,7,11,13,17,19,23,29,31,37]
def admissible(c):
    return all(len({x%p for x in c})<p for p in P if p<=len(c))
def windows(D):
    got=set()
    def visit(t,j):
        if len(t)<18:return
        if j==len(P) or P[j]>len(t):
            assert len(t)==18
            got.add(tuple(t))
            return
        p=P[j]
        if len({x%p for x in t})<p:visit(t,j+1)
        else:
            for r in range(1,p):
                visit([x for x in t if x%p!=r],j+1)
    visit(list(range(D+1)),0)
    return sorted(got)
def check(D):
    pats=windows(D)
    pairs=[]
    for t in pats:
        for u in pats:
            for k,off in enumerate(t[1:],1):
                c=sorted(set(t)|{off+x for x in u})
                if admissible(c):
                    pairs.append((k,off,c))
    return pats,pairs
patterns,pairs=check(74)
offs={t:sorted({off for k,off,c in pairs if tuple(c[:18])==t}) for t in patterns}
assert len(patterns)==22 and len(pairs)==8
assert all(0<off<=12 for k,off,c in pairs)
assert all(len(t)<=2 for t in offs.values())
red=[0,4,6,10,12,16,24,30,34,40,42,46,52,54,60,66,70,72,76]
assert admissible(red)
if '--red' in sys.argv:
    assert len(red)<19,'19 admissible shifts in span 76'
print(json.dumps(dict(rows=out,offsets=[(t,v) for t,v in offs.items() if v],
    red76=red,rationals=dict(increase=rat(a),normal=rat((1+a)*(1+F(64,15)*u)),
    margin=rat(F(1,10000)),min_q=rat(1-25*a))),indent=2))
