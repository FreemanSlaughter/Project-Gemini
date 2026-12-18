"""Verify the exact relative diameters of all 50-tuples (Python 3.10+, no packages).
Usage: python3 r23_relative50.py [D]
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,sys
P=[p for p in range(3,50) if all(p%d for d in range(2,isqrt(p)+1))]
N=1<<len(P)
def check(c):
    if not c:raise ValueError("relative tuple check failed")

def sharp(mask,d):
    # Show that even [0,d-1] with the left endpoint fixed cannot work.
    # Bit x marks x. Each multiplication-free mask hits a single progression.
    holes=[[sum(1<<j for j in range(i,d,p)) for i in range(p)]
           for b,p in enumerate(P) if not mask>>b&1]
    def possible(active,start):
        if active.bit_count()<50:return False
        for j in range(start,len(holes)):
            row=holes[j]
            if all(active&r for r in row):
                return any(possible(active&~r,j+1) for r in row[1:])
        return True
    return not possible((1<<d)-1,0)

def values(doc):
    check(doc['odd_primes']==P)
    upper=[125]*N
    lower=[0]*N
    for mask,t in doc['upper']:
        check(0<=mask<N and len(t)==len(set(t))==50 and t==sorted(t) and t[0]==0)
        for b,p in enumerate(P):
            check(mask>>b&1 or len({x%p for x in t})<p)
        upper[mask]=min(upper[mask],t[-1])
    for mask,d in doc['lower']:
        check(0<=mask<N and 49<=d<=123 and sharp(mask,d))
        lower[mask]=max(lower[mask],d)
    for b in range(len(P)):
        for i in range(N):
            j=i|(1<<b)
            upper[j]=min(upper[j],upper[i])
            lower[i]=max(lower[i],lower[j])
    check(upper==lower)
    return upper

def summary(d):
    q=F(40043,10000);theta=F(999,2000)
    check(q*theta>2 and F(26,25)*theta<1 and F(499,1000)*q<2)
    out=dict(theta=theta,quotient=q,red_theta=F(499,1000),distinct=len(set(d)),cases=N)
    for mask in [0,1,2,3,4,5,6,7,15,31,63,127,255,511,1023,2047,4095,8191,16383]:
        out['d_'+str(mask)]=d[mask]
    for b,p in enumerate(P):
        out['strict_'+str(p)]=sum(x>d[i|1<<b] for i,x in enumerate(d))
    return {k:dict(num=F(v).numerator,den=F(v).denominator) for k,v in out.items()}

if __name__=="__main__":
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    d=values(data)
    check(summary(d)==data['rationals'])
    print(len(d),'patterns verified,',len(set(d)),'distinct normalized diameters')
    print('mask 0..7',d[:8])
    print('primorial cases',[d[(1<<b)-1] for b in range(15)])
    if len(sys.argv)>1:
        D=int(sys.argv[1]);check(D>=1)
        s=sum(1<<b for b,p in enumerate(P) if D%p==0)
        t=next(t for a,t in data['upper'] if (s&a)==a and t[-1]==d[s])
        h=[x*(1+D%2) for x in t]
        print('D',D,'relative diameter',h[-1],'span',D*h[-1],'indices',h)
