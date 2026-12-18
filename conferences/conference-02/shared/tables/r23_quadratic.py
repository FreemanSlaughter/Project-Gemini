from r23_palette import *
from math import prod
P=[4,8,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
def conductor(mask):
 return (8 if mask&2 else 4 if mask&1 else 1)*prod(p for i,p in enumerate(P) if i>=2 and mask>>i&1)
def unit(mask,x):
 v=1
 if mask&1:v*=1 if x%4==1 else -1
 if mask&2:v*=1 if x%8 in [1,7] else -1
 for i,p in enumerate(P):
  if i>=2 and mask>>i&1:
   v*=1 if pow(x,(p-1)//2,p)==1 else -1
 return v
# Python 3.10+. Compile the companion C++17 program and pass its path.
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
def sums(y,p):
    n=len(y)
    c=Counter(i%p for i in y)
    m=sum(v%2 for v in c.values())
    return p*m-m*m-sum(v*v+12*v for v in c.values())-36*p
def invert(p,T):
    # If X<=Z, the mass of Z-X is 98. Correlate against each shift.
    C=[sum(i%p==j for i in T) for j in range(p)]
    U=[0]+[1 if pow(i,(p-1)//2,p)==1 else -1 for i in range(1,p)]
    F=[sum(U[(j-t)%p] for t in T) for j in range(p)]
    cand=0
    for V in range(-98,99,2):
        rows=[[v for v in range(-c,c+1,2) if abs(v*p-V-f)<=98] for c,f in zip(C,F)]
        if not all(rows):continue
        check(all(len(row)==1 for row in rows))
        v=[row[0] for row in rows]
        if sum(v)!=V:continue
        cand+=1
        check(any(sum(x*U[(j+a)%p] for j,x in enumerate(v))>C[-a%p] for a in range(p)))
    return cand
def replay(program,extra):
    T=json.loads((root/'r23_palette.json').read_text())['pool98']
    verify_tuple(T,98)
    check(T[0]==0 and T[-1]==546)
    ys=[[t-i for t in T if i<=t<=i+510] for i in T[:9]]
    y=ys[0]
    check(len(y)==92)
    check(P==[4,8]+[p for p in range(3,98) if prime(p)])
    more=[p for p in range(98,179) if prime(p)]
    src=(root/'r23_quadratic.cpp').read_text()
    check('P[]={'+','.join(map(str,P))+'}' in src)
    check('for(int q:{'+','.join(map(str,more))+'})' in src)
    data=''.join(' '.join(map(str,[len(row)]+row))+'\n' for row in ys)
    missing=subprocess.run([str(Path(program).resolve())],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
    check(len(missing)==78 and sorted(missing)==sorted(extra))
    check(len({key.split('_')[0] for key in missing})==49)
    for key,t in extra.items():
        b,e=map(int,key.split('_'))
        q=conductor(b)
        verify_tuple(t,50)
        check(t[-1]-t[0]<=510 and all(gcd(x,q)==1 and unit(b,x)==e for x in t))
    red=extra['4_1']
    check(red[-1]-red[0]==510)
    cand=sum(invert(p,T) for p in range(101,274) if prime(p))
    margin=min(sums(y,p) for p in range(179,256) if prime(p))
    check(margin>0 and 56*257>92**2+13*92)
    low=92*(1-F(6,101))-F(92**2,101**2)
    high=36+18*F(184,101)
    check(low>high)
    return dict(small=2**26-1,larger=len(more)*2**26,misses=len(extra),red=510,
                candidates=cand,min_margin=margin,lower=low,upper=high,uniform=546,odd=510)
if __name__=='__main__':
    doc=json.loads((root/'r23_quadratic.json').read_text())
    v=replay(sys.argv[1],doc['extra'])
    print(v)
    check({k:dict(num=x.numerator,den=x.denominator) for k,x in v.items()}==doc['rationals'])
