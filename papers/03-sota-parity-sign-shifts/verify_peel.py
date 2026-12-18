from collections import defaultdict
from itertools import permutations
from math import factorial as fac, prod,comb,lcm
from fractions import Fraction as Q
from pathlib import Path
import json
def profile(doc):
    groups=[(set(permutations(a)),c) for a,c in zip(doc['basis'],doc['coeff']) if c]
    bs=[(v,c) for orb,c in groups for v in orb]
    D=fac(26)*lcm(*range(1,12))**2
    I=0
    J=defaultdict(int)
    for orbit,x in groups:
        a=next(iter(orbit))
        for b,y in bs:
            n=6+sum(a)+sum(b)
            w=x*y*len(orbit)*prod(fac(i+j) for i,j in zip(a,b))
            I+=w*(D//fac(n-1))
            for i,j in zip(a,b):
                J[n,i+j+2]+=w*(D//((i+1)*(j+1)*fac(n)))*(i+j+1)*(i+j+2)
    assert Q(sum(J.values()),I)==Q(doc['M']['num'],doc['M']['den'])
    T=[0]*27
    for (n,r),v in J.items():
        for l in range(r+1,n+1):
            T[l]+=v*comb(n,l)*comb(l-1,r)*(-1)**(l-r-1)
    assert sum(T)==sum(J.values())
    return [Q(x,I) for x in T]

from runpy import run_path
import sys
assert __debug__
def run():
    root=Path(__file__).resolve().parent
    if not (root/'verify_buchstab.py').exists():
        root=next((root.parent/'papers').glob('03-*'))
    T=profile(json.loads((root/'r22orbit5_10.json').read_text()))
    aux=run_path(str(root/'verify_buchstab.py'))
    S=[Q(15,2),Q(6),Q(9,2),Q(13,4)]
    beta=Q(24999999,10**8)
    a=Q(11,50)
    out={}
    scale=10**10
    def put(key,x):
        out[key]=dict(num=str(x.numerator),den=str(x.denominator))
    put('beta',beta)
    put('a',a)
    f=[aux['sieve_bounds'](int(4*s),4,22)[0] for s in S]
    F=aux['sieve_bounds'](12,2,22)[2]
    def down(x):return Q(x*scale//1,scale)
    def up(x):return -down(-x)
    for t,odd in aux['coefficients']([209,210]):
        assert 2*(beta+a)+Q(12,t)<1 and 2*beta<Q(1,2)
        tail=sum(T)
        prefix=str(t)+'_'
        gains=[]
        for i,(s,low) in enumerate(zip(S,f),1):
            x=4*s/t
            assert 0<x<1 and beta*(2-x)+s/t<Q(1,2)
            v=sum(c*x**l for l,c in enumerate(T))
            assert 0<v<tail and 0<low<F
            score=down(beta*(low*(tail-v)-(F-low)*v/a))
            gains.append(score)
            put(prefix+'gain'+str(i),score)
            put(prefix+'tail_hi'+str(i),up(v))
            tail=v
        good=down(sum(odd[:11:2])/(2*t))
        cost=up(F)
        gap=sum(gains)+good-cost
        assert (gap>0 if t==210 else gap<0)
        for key,x in [('good',good),('cost',cost),('gap',gap)]:put(prefix+key,x)
        print(t,*[int(x*scale) for x in gains+[good,cost,gap]])
    assert len(out)==24
    return dict(tier="Exact rational arithmetic",framework="Paper 03 projected tails, generalized BV and linear sieve as analytic inputs",note="b0=11, t=210. Same lower certificate fails at t=209. Rows rounded outwards in units 1e-10.",rationals=out)
if __name__=='__main__':
    certificate=run()
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(certificate,indent=2)+'\n')
