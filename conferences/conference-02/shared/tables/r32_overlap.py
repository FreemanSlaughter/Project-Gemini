"""Disjoint opposite translates. All arithmetic uses integers or fractions."""
from fractions import Fraction as Q
from math import factorial as F
from pathlib import Path
import argparse,json

def check(red):
    # radial endpoints z=|2v-1|=0,1
    radial=[6*h*h*sum(sum((h*(1+j))**i*(h*(1-j))**(k-i)
             for i in range(k+1))/(k+2) for k in range(8))
             for j,h in [(0,Q(1,4)),(1,Q(1,6))]]
    if min(radial)<=Q(108,1000): raise SystemExit('FAIL radial')
    # E(z) >= log(D/z)+31z/36 for 0<z<=D
    D=Q(5,9)
    # right sum on [1,5], degree 23 lower Taylor
    n=5 if red else 240
    low=sum(sum((-Q(i,n))**j/F(j) for j in range(24))/i for i in range(n+1,5*n+1))
    offset=low+sum(Q((-1)**j,j*F(j)) for j in range(1,8))
    loglow=2*sum(Q(2,7)**j/j for j in range(1,12,2))
    if offset+loglow<=0: raise SystemExit(f'FAIL E1 constant at n={n}, margin {(offset+loglow)*10**6//1} millionths (floor)')
    # replace large fractions by outward micro lower bounds
    def down(x): return Q(x*10**6//1,10**6)
    if down(offset)+down(loglow)<=0 or 1-D/4<Q(31,36): raise SystemExit('FAIL logarithm')
    shape=sum(Q(F(i)*F(j),4*F(i+j+4)) for i in range(7) for j in range(7))
    shape1=sum(Q(2*F(i+1)*F(j),4*F(i+j+5)) for i in range(7) for j in range(7))
    if shape<Q(178,10000) or shape1<Q(82,10000): raise SystemExit('FAIL shape')
    def factor(l,t):
        return 2**(l+3)*sum((-3)**i*Q(31,36)**j*D**(2+i+j+t)/F(i)/(2+i+j+t)**(l-j+1)
                             for i in range(8) for j in range(l+1))
    factors=[factor(l,0) for l in [1,3,5,7,9]]
    extra=[factor(l,1) for l in [1,3,5,7,9]]+[Q(0)]
    factors.append(4*D*D*(1-3*D*Q(2,3)**12))
    savings=[Q(108,1000)*(down(v)*Q(178,10000)+down(w)*Q(82,10000)) for v,w in zip(factors,extra)]
    cuts=[int(x*10**6) for x in savings]
    if cuts[0]<1640 or min(cuts[1:])<2300: raise SystemExit('FAIL uniform')
    prev=json.loads(Path(__file__).with_name('r32_thirteen.json').read_text())
    def rat(x): return dict(num=x.numerator,den=x.denominator)
    results={}
    for j,k in enumerate([7,9,11,13],1):
        cost=prev['fixed_micro']+sum(prev['angular_micro'][:j+1])-sum(cuts[:j])
        limit=[807000,954000,1092000,1225000][j-1]
        if cost>=limit: raise SystemExit(f'FAIL k={k}, cost {cost} >= {limit}')
        results[str(k)]=dict(price=rat(Q(cost,10**6)),budget=rat(Q(limit,10**6)),floor=rat(1-Q(4*limit,5*10**6)))
    return dict(tier='Elementary analysis and rational checks',framework='Full marked sublists below half, [1/4,1/3] pinning, cap four, finite deviations through stated length',
              radial=[rat(x) for x in radial],mesh=n,offset=rat(down(offset)),loglow=rat(down(loglow)),
              shape=rat(shape),shape1=rat(shape1),extra=[rat(down(x)) for x in extra],factors=[rat(down(x)) for x in factors],savings_micro=cuts,results=results)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    opt=p.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(opt.red)
    if opt.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if data!=json.loads(path.read_text()): raise SystemExit('FAIL mismatch')
    print('PASS',data)
