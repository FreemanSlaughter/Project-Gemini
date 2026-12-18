"""Independent check of the DMS R22 two-residue H3 exchange. Python 3.9+.
Input witness adapted from A. Kapila, https://hexagonmath.org/2610.00419v2
(CC BY 4.0), continuation_next/m3_witness.csv in the linked bundle.
Only the entries at 19753 and 29663 change. No analytic estimates proved here.
"""
import json, hashlib, sys
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from bisect import bisect_left
def check(cond):
    if not cond: raise ValueError('certificate failed')
def primes(n):
    for p in range(2,n+1):
        if all(p%d for d in range(2,isqrt(p)+1)): yield p
def verify(obj):
    K,D=110070,1357778
    ps=list(primes(K))
    rs=obj['residues']
    check(len(ps)==len(rs)==10460)
    for old in (True,False):
        lo,hi=(-627106 if old else -627086),731876
        a=bytearray([1])*(hi-lo+1)
        for p,r in zip(ps,rs):
            check(type(r) is int and 0<=r<p)
            if old: r={19753:855,29663:19960}.get(p,r)
            for i in range((r-lo)%p,len(a),p): a[i]=0
        t=[lo+i for i,v in enumerate(a) if v]
        check(len(t)==K and (t[0],t[-1])==(lo,hi))
        if old:
            base=set(t)
            continue
        check(base-set(t)=={-627106,-627098} and set(t)-base=={731716,731872})
        check(hashlib.sha256(''.join('%d\n'%i for i in t).encode()).hexdigest()==obj['tuple_sha256'])
    B=sum(bisect_left(t,x-D) for x in t)
    n=B
    for i,x in enumerate(t):
        if t[-1]-x<=D: break
        for y in reversed(t):
            if y-x<=D: break
            n-=1
    check(n==0 and B==3639)
    rho=F(9457552011682609,36028797018963968)
    q=F('11.42888323139851')
    C=F('2.185545128531e-8')
    margin=rho*q-3-B*C
    check(margin>F('3.04668e-8'))
    for name,z in [('rho',rho),('q_lower',q),('C_upper',C),('margin',margin),('B',F(B)),('D',F(D)),('K',F(K))]:
        check(obj['rationals'][name]==dict(num=z.numerator,den=z.denominator))
    print('K',K,'D',D,'B',B,'first',lo,'last',hi,'margin',margin)
if __name__=='__main__':
    verify(json.loads(Path(__file__).with_name('r22_h3_1357778.json').read_text()))
