"""Outward integer upper sums after canceling the tiny-share singularities."""
from fractions import Fraction as Q
from pathlib import Path
import argparse,json

def check(red):
    n=24 if red else 288
    R=10**15
    def up(p,q):
        if q<=0 or p<0: raise SystemExit('FAIL denominator or sign')
        return (R*p+q-1)//q
    # x=i/n, t=j/n. b=1/2-x*(1-t), c=1/2-x*t.
    triple=star=tri=0
    for i in range(n//4):
        for j in range(n//2):
            if 6*i*(n-j-1)>=n*n: continue
            b=max(n*n//3,n*n//2-(i+1)*(n-j))
            c=n*n//2-(i+1)*(j+1)
            # 8/3 - 8e2 = 2/3-4x+6x^2+2x^2(1-2t)^2
            p=2*n**4-12*i*n**3+18*(i+1)**2*n*n+6*(i+1)**2*(n-2*j)**2
            triple+=up(p,3*n*n*b*c)
            # s=i/n, larger of u,v = j/n. t=k/n. area 1/n^3.
            # star uses v=j/n, u=v*t; factor v
            for k in range(n):
                w=n*n-(j+1)*(k+1)
                star+=up(8*(i+1)*(n**3-i*j*k)*(j+1),n*n*w*b*c)
                # triangle uses u=j/n, v=u*t; factor u
                if 6*i*w>=n**3: continue
                B=max(n**3//3,n**3//2-(i+1)*(n*n-j*k))
                C=n**3//2-(i+1)*(j+1)*(k+1)
                tri+=up(8*(i+1), (n-j-1)*C)+up(8*(i+1)**2*(j+1),B*C)
    one=0
    for i in range(n//12,n//4):
        for j in range(max(i,n//3-1-i),n//4):
            for k in range(j,min(n//4,2*n//3-i-j)):
                d=i*j*k*max(n//3,n-i-j-k-3)*(6 if i==k else (2 if i==j or j==k else 1))
                one+=up(8*((i+1)*(j+1)+(i+1)*(k+1)+(j+1)*(k+1)),n*d)
    vals=dict(triple=Q(triple,R),star=Q(star,R),triangle=Q(tri,R),one_big=Q(one,R))
    vals['sum']=sum(vals.values())
    budget=Q(696,1000)
    if vals['sum']>=budget: raise SystemExit(f"FAIL price {vals['sum']} >= {budget}")
    vals.update(price=budget,floorU=2+Q(4,3)-budget,floorP=1-Q(3,4)*budget)
    return dict(tier='Rational cell bounds, elementary integrations on paper',
                framework='Full marked sublists below half, pinning [1/4,1/3], finite deviations through length four only, nonnegative density',
                mesh=n,scale=R,prices={k:dict(num=v.numerator,den=v.denominator) for k,v in vals.items()})
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--red',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',data['prices'])
