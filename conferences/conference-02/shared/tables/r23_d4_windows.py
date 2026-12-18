"""Check two lists of progressions and all diameter comparisons. For m=4,5 combine with r23_d4_large.cpp."""
from pathlib import Path
from math import isqrt
import json

def check(ok):
    if not ok: raise ValueError("bad tuple or arithmetic")

def verify(k,left,right,excluded):
    sieve=bytearray([1])*(k+1)
    for p in range(2,isqrt(k)+1):
        if sieve[p]:
            for j in range(p*p,k+1,p):sieve[j]=0
    primes=[p for p in range(2,k+1) if sieve[p]]
    check(len(primes)==len(excluded))
    alive=bytearray([1])*(right-left+1)
    for p,r in zip(primes,excluded):
        check(type(r)==int and 0<=r<p)
        for j in range((r-left)%p,len(alive),p):alive[j]=0
    check(sum(alive)==k and alive[0]==alive[-1]==1 and sum(alive[:-1])<k)
    print(k,len(primes),"witnesses checked and fixed-window red control passed")

def table():
    rows=[(2580,1226,23866,23154),(122000,-872626,651086,1569730),
          (5950000,-49958602,48467956,105095530),(290000000,-3083200891,3083200891,6487999998)]
    out={}
    for m,(k,l,r,old) in enumerate(rows,2):
        d=r-l
        check(0<d<old)
        print("m",m,"diameter",d,"gain",old-d)
        for key,x in dict(k=k,left=l,right=r,old=old,span=d,gain=old-d,red_count=k-1).items():
            out[f"m{m}_{key}"]=dict(num=x,den=1)
    return out
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix(".json").read_text())
    check(data['rationals']==table())
    verify(2580,1226,23866,data["exclude2"])
    verify(122000,-872626,651086,data["exclude3"])
