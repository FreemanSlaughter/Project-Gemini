"""Exact check for cyclic prime-power quotients, Paper 02.
Run python3 r23_cyclic.py beside the JSON certificate.
"""
from fractions import Fraction as F
from math import isqrt,prod
import json
from pathlib import Path

def check(b):
    if not b:raise ArithmeticError('cyclic certificate failed')

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def replay():
    rows=[]
    for ell in [2,3,5,7,11]:
        x=49
        d=1
        while d<8192:
            d*=ell
            y=z=x*ell
            for i in (range(1,61) if d==4 else range(60,0,-1)):
                p=i*d+1
                if p<=47 or not prime(p):continue
                if i%ell:y+=y//(p-1)
                z+=z//(p-1)
            check(y<=z and 100*z<=6066*d)
            rows.append([ell,d,y,z])
            x=y
    H30=sum(F(1,i) for i in range(1,31))
    H60=sum(F(1,i) for i in range(1,61))
    P=prod(F(p,p-1) for p in range(2,48) if prime(p))
    check(H30<4 and H60<5)
    tail=F(6066,100)/(1-F(5,8192))
    big=49*F(53,52)/(1-F(2,12))
    check(big<tail<F(607,10)<61)
    red=P*F(rows[12][3],8192)
    upper=P*F(607,10)
    check(437<red<upper<438)
    check(rows[12]==[2,8192,496880,496897])
    def pair(x):
        return dict(num=x.numerator,den=x.denominator)
    rats={k:pair(v) for k,v in dict(H30=H30,H60=H60,P=P,tail=tail,big=big,red=red,upper=upper,linear=438).items()}
    return rows,rats

if __name__=='__main__':
    d=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(replay()==(d['rows'],d['rationals']))
    print(len(d['rows']),'finite stages, harmonic bounds, two tails and red control verified')
