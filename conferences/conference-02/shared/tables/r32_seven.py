"""Outward rational bounds for U through length seven."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
from math import comb

def check(red):
    n=12 if red else 1200
    R=10**15
    def up(p,q):
        if p<0 or q<=0: raise SystemExit("FAIL sign")
        return (R*p+q-1)//q
    pair=small=two=four=0
    for i in range(n//3,n//2):
        # D=w(x)-(3x-1/4)
        d=lambda j:4*j*n-16*j*j+n*n
        pair+=up(max(d(i),-3*d(i+1)),4*n*i*(n-i))
    for i in range(n//4):
        small+=up(n-4*i,n*(n-i))
        # 3/2 integral s / bc
        two+=up(6*(i+1),n*(n-2*(i+1))) if i<n//6 else up(27*(i+1),2*n*(2*n-3*(i+1)))
    for i in range(n):
        for j in range(n):
            z=n*n+i*n+i*j
            four+=up((i+1)*(j+1),z*(z+i*j))
    root=Path(__file__).resolve().parent
    old=json.loads((root/'r31_halfmarks.json').read_text())
    def mass(r,b):
        units=next(v['units'] for v in old['bins'] if (v['regular'],v['big'])==(r,b))
        base=comb(r-1,2)
        return Q(units,old['scale']*max(base,comb(r,3)-base))
    # New regular cells with one tiny share, its weight cancels.
    N=360
    L=N//12
    counts={(4,1):0,(5,0):0,(6,0):0}
    def rec(k,last,run,low,prod,slack):
        if k==4 and slack>4*L:
            counts[k,1]+=up(3,12*prod)
        if k in (5,6) and slack<L+k:
            counts[k,0]+=up(1,prod)
        if k==6: return
        for x in range(last,min(3*L,slack)):
            if any(i+x>=3*L and i+x+j+1<=4*L for i,j in low): continue
            new=low+[(i+x,j+1) for i,j in low if i+x<3*L]
            nr=run+1 if x==last else 1
            rec(k+1,x,nr,new,prod*x*nr,slack-x)
    rec(0,L,0,[(0,0)],1,N)
    cost=dict(small=Q(small,R),big=Q(pair,R),two=Q(two,R),four=Q(16*two*four,R*R),
              onebig=Q(5,4)*mass(3,1)+Q(9,4)*mass(4,1)+Q(45,2)*mass(5,1)+Q(15,4)*mass(6,1),
              nobig=Q(3,2)*mass(5,0)+240*mass(6,0)+480*mass(7,0),
              tiny=Q(54*(counts[4,1]+counts[5,0])+576*counts[6,0],R))
    total=sum(cost.values())
    target=Q(15,16)
    if total>=target: raise SystemExit(f'FAIL total {total} >= {target}')
    def rat(x): return dict(num=x.numerator,den=x.denominator)
    return dict(tier='Exact rational sums plus elementary analysis',framework='Full marked sublists below half, [1/4,1/3] pinning, finite deviations through length seven, cap four',
                n=n,mesh=N,scale=R,tiny={f'{k}_{b}':rat(Q(c,R)) for (k,b),c in counts.items()},
                prices={k:rat(v) for k,v in dict(**cost,total=total,target=target,floor=1-Q(4,5)*target).items()})
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--write',action='store_true')
    cli.add_argument('--red',action='store_true')
    args=cli.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL mismatch')
    print('PASS',data)
