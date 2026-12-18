from math import isqrt,prod
from pathlib import Path
import json
def sieve(k,h):
    y=h*(k-1)+1
    ps=bytearray([1])*(y+1)
    for p in range(2,isqrt(y)+1):
        if ps[p]:ps[p*p::p]=bytes(len(ps[p*p::p]))
    P=[p for p in range(2,y+1) if ps[p]]
    a,b=prod(p-1 for p in P),prod(P)
    z=b*(y-1)//a
    if not (z*a<=b*(y-1)<(z+1)*a):raise ArithmeticError()
    return z,y
def rows():
    for k in [50,455,3560,209000]:
        for h in [2,3,4,5,6,8,12,16]:
            if h*(k-1)>500000: continue
            z,y=sieve(k,h)
            print(k,h,z,y)
            yield f'k{k}_h{h}', dict(num=z,den=1)
if __name__=='__main__':
    data=dict(rows())
    if json.loads(Path(__file__).with_suffix('.json').read_text())['rationals']!=data:raise ValueError()
