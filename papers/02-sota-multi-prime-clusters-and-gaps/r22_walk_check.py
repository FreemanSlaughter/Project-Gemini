"""DMS paper 02. Verify the finite weighted-search output. Python 3.9+."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json

def check(ok):
    if not ok:
        raise ValueError("invalid certificate")

def verify(data):
    # Explicit sieve for the primes up to K.
    k=110070
    small=bytearray([1])*(k+1)
    for p in range(2,isqrt(k)+1):
        if small[p]:
            for j in range(p*p,k+1,p):
                small[j]=0
    ps=[p for p in range(2,k+1) if small[p]]
    lo,hi=data["lo"],data["hi"]
    check(k==data["k"] and len(ps)==len(data["residues"])==10460)
    keep=bytearray([1])*(hi-lo+1)
    for p,r in zip(ps,data["residues"]):
        check(type(r)==int and 0<=r<p)
        for j in range((r-lo)%p,len(keep),p):
            keep[j]=0
    for x in data["remove"]:
        check(lo<=x<=hi and keep[x-lo])
        keep[x-lo]=0
    t=[lo+i for i,v in enumerate(keep) if v]
    check(len(t)==k and (t[0],t[-1])==(lo,hi))
    check(sha256("".join("%d\n"%x for x in t).encode()).hexdigest()==data["tuple_sha256"])
    def count(d):
        # Monotone left pointer and independent enumeration.
        i=n=0
        for y in t:
            while y-t[i]>d:
                i+=1
            n+=i
        c=0
        for x in t:
            if hi-x<=d:break
            for y in reversed(t):
                if y-x<=d:break
                c+=1
        check(n==c)
        return n
    rho=F(9457552011682609,2**55)
    q,qs=F("11.42888323139851"),F("11.428883688")
    P,R,S=F("2.185545128531e-8"),F("2.12214e-8"),F("2.12089e-8")
    z={"rho":rho}
    print("K",k,"prime count",len(ps),"endpoints",lo,hi)
    # The inverse of the cost table. The first uncharged difference
    # determines the least feasible span even in the presence of ties.
    diffs=sorted((y-x for x in t[:300] for y in t[-300:]), reverse=True)
    for label,v,w in [("kapila",q,P),("trace",q,R),("norm",qs,R),("fine",qs,S),("cell",F("11.42890502"),R),("multi",F("11.42892230"),F("2.1222e-8"))]:
        d=data["rationals"][label+"_d"]["num"]
        check(type(d)==int and d%2==0 and 2<=d<=hi-lo)
        b=count(d)
        prev=count(d-2)
        check(prev*w>=rho*v-3>b*w)
        allowance=(rho*v-3)/w
        budget=(allowance.numerator-1)//allowance.denominator
        check(b<=budget<prev and budget<len(diffs))
        check(max(hi-t[300],t[-301]-lo)<d and diffs[budget]==d)
        print(label,d,b,prev,"budget",budget,"margin",rho*v-3-b*w)
        for tag,val in dict(q=v,c=w,d=F(d),b=F(b),prev=F(prev),margin=rho*v-3-b*w).items():
            z[label+"_"+tag]=val
    check(data["rationals"]=={key:dict(num=v.numerator,den=v.denominator) for key,v in z.items()})

if __name__=="__main__":
    verify(json.loads(Path(__file__).with_name("r22_walk.json").read_text()))
