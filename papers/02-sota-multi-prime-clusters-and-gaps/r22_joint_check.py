"""Reconstruct the seven-point exchange in paper 02 using Python 3.9+."""
from bisect import bisect_left
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json

def require(test):
    if not test:
        raise ValueError("certificate failed")

def load(filename):
    return json.loads(Path(__file__).with_name(filename).read_text())

seed=load("r22_core.json")["rows"][1]
update=load("r22_joint.json")
K=110070
ps=[p for p in range(2,K+1) if all(p%i for i in range(2,isqrt(p)+1))]
require(len(ps)==len(seed["residues"])==10460)
lo,hi=-627106,731876
keep=bytearray([1])*(hi-lo+1)
for p,r in zip(ps,seed["residues"]):
    for j in range((r-lo)%p,len(keep),p):
        keep[j]=0
base={lo+i for i,v in enumerate(keep) if v}
drop,add=set(update["delete"]),set(update["insert"])
require(len(base)==K and len(add)==len(drop)==7 and drop<=base and not base&add)
t=sorted((base-drop)|add)
require(len(t)==K and min(t)==-627014 and max(t)==731882)
require(sha256("".join("%d\n"%i for i in t).encode()).hexdigest()==update["tuple_sha256"])
ind=bytearray(t[-1]-t[0]+1)
for x in t:
    ind[x-t[0]]=1
for p,r in zip(ps,seed["residues"]):
    a=update["omissions"].get(str(p),r)
    require(0<=a<p and not any(ind[(a-t[0])%p::p]))

rho=F(9457552011682609,2**55)
q=F('11.42888323139851')
P,R=F('2.185545128531e-8'),F('2.12214e-8')
z=dict(rho=rho,q=q,P=P,R=R)
for d in range(1357778,1357755,-2):
    b=sum(bisect_left(t,x-d) for x in t)
    n=b
    for x in t:
        if t[-1]-x<=d: break
        for y in reversed(t):
            if y-x<=d: break
            n-=1
    require(n==0)
    z["B_"+str(d)]=F(b)
    for label,price in (("P",P),("R",R)):
        z[label+"_"+str(d)]=rho*q-3-b*price
require(update["rationals"]=={k:dict(num=v.numerator,den=v.denominator) for k,v in z.items()})
require(z["P_1357776"]>F("3.36443e-7") and z["R_1357762"]>F("1.73196e-7"))
print("K =",len(t),"primes =",len(ps),"B(1357776) =",z["B_1357776"],"B(1357762) =",z["B_1357762"])
