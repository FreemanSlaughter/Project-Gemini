"""Paper 02. Rebuild Y from X's residue list and replacements. Python 3.9+."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
import json

def load(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def check(ok):
    if not ok: raise ValueError("inconsistent witness")

def make(data,source=None):
    k=110070
    primes=bytearray([1])*(k+1)
    for p in range(2,isqrt(k)+1):
        if primes[p]:
            for j in range(p*p,k+1,p): primes[j]=0
    ps=[p for p in range(2,k+1) if primes[p]]
    old=load("r22_walk.json")["residues"]
    check(len(old)==len(ps)==10460)
    lo,hi=data["lo"],data["hi"]
    if source is not None:
        check(len(data["excluded"])==len(old))
        delta=[[p,r] for p,r,s in zip(ps,data["excluded"],old) if r!=s]
    else:
        delta=data["changes"]
    changes=dict(delta)
    check(len(changes)==len(delta) and set(changes)<=set(ps))
    alive=bytearray([1])*(hi-lo+1)
    for p,s in zip(ps,old):
        r=changes.get(p,s)
        check(type(r)==int and 0<=r<p and (s!=r or p not in changes))
        for j in range((r-lo)%p,len(alive),p): alive[j]=0
    whole=[i+lo for i,v in enumerate(alive) if v]
    omit=sorted(set(whole)-set(source)) if source is not None else data["omit"]
    cut=set(omit)
    check(len(cut)==len(omit) and cut.issubset(whole))
    t=[x for x in whole if x not in cut]
    check(len(t)==k and t[0]==lo and t[-1]==hi and (source is None or t==source))
    def count(d):
        i=n=0
        for y in t:
            while y-t[i]>d: i+=1
            n+=i
        return n
    diffs=sorted((y-x for x in t[:300] for y in t[-300:]),reverse=True)
    rho=F(9457552011682609,2**55)
    q=F("11.42888323139851")
    z={"rho":rho}
    for lab,v,w in [("original",q,F("2.185545128531e-8")),("trace",q,F("2.12214e-8")),
                    ("cell",F("11.42890502"),F("2.12214e-8")),
                    ("multi",F("11.42892230"),F("2.1222e-8")),
                    ("beads",F("11.42892269521"),F("2.12070e-8"))]:
        a=(rho*v-3)/w
        budget=(a.numerator-1)//a.denominator
        d=diffs[budget]
        check(max(hi-t[300],t[-301]-lo)<=d-2)
        b,red=count(d),count(d-2)
        check(b==sum(x>d for x in diffs) and red==sum(x>=d for x in diffs))
        slack=rho*v-3-b*w
        fail=rho*v-3-red*w
        check(fail<0<slack and b<=budget<red)
        print(lab,budget,d,b,red,float(slack),float(fail))
        for key,val in dict(q=v,price=w,budget=F(budget),span=F(d),pairs=F(b),red_pairs=F(red),margin=slack,red_margin=fail).items():
            z[lab+"_"+key]=val
    print(lo,hi,len(changes),"changes,",len(omit),"omitted,",count(1357334),"pairs at 1357334")
    return dict(lo=lo,hi=hi,changes=delta,omit=omit,k=k,
                tier="Exact finite witness | gap conclusions depend on preprint inputs",
                framework="Paper 02, residue changes from r22_walk.json, strict deletion test",
                tuple_sha256=sha256("".join("%d\n"%x for x in t).encode()).hexdigest(),
                rationals={key:dict(num=v.numerator,den=v.denominator) for key,v in z.items()})

if __name__=="__main__":
    data=load("r23_overlap.json")
    check(data==make(data))
