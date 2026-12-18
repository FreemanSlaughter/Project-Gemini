"""Upper sums for the half-mark comparison through length five."""
from fractions import Fraction as Q
from pathlib import Path
import argparse,json

def check(red):
    n,m=(24,96) if red else (192,960)
    R=10**15
    def up(p,q):
        if p<0 or q<=0: raise SystemExit('FAIL price sign')
        return (R*p+q-1)//q
    # lambda=61/50; 2-2*lambda=-11/25.
    triple=0
    for i in range(m//4):
        for j in range(m//2):
            if 6*i*(m-j-1)>=m*m: continue
            lo=(-11*m*m+100*i*m)*m*m-100*i*i*(m*m+j*j+(m-j)**2)
            hi=(-11*m*m+100*(i+1)*m)*m*m-100*(i+1)**2*(m*m+(j+1)**2+(m-j-1)**2)
            triple+=up(max(-lo,3*hi),25*m*m*(m*m//2-(i+1)*(m-j))*(m*m//2-(i+1)*(j+1)))
    D=n*n
    sums=[0,0,0]
    for i in range(n):
        for j in range(n//2):
            # Lowercase and uppercase endpoints use units of 1/D.
            a=i*j; A=(i+1)*(j+1)
            b=n*j; B=n*(j+1)
            g=max(b,D-A-B); G=D-a-b
            if b>=G: continue
            bot=a*a+b*b+g*g; top=A*A+B*B+G*G
            for l,(left,right) in enumerate([(0,A),(b,min(D//2,A+B,G)),(g,D//2)]):
                if left>=right: continue
                for k in range(m//4):
                    v=max(left,D-(m*D+6*k-1)//(6*k)) if k else left
                    if v>=right: break
                    pn=right-v
                    pd=A if l==0 else a
                    if pn*(2 if l==2 else 1)>=pd:
                        pn,pd=1,(2 if l==2 else 1)
                    khi=min(2*D*D,top+v*v+(D-v)**2)
                    klo=bot+right*right+(D-right)**2
                    lo=(-11*m*m+100*k*m)*D*D-100*k*k*khi
                    hi=(-11*m*m+100*(k+1)*m)*D*D-100*(k+1)**2*klo
                    price=max(-lo,3*hi) if l==0 else l*max(hi,-3*lo)
                    # volume du dbeta ds = 1/(D*m); gamma >= g/D.
                    den=25*(m*D//2-(k+1)*(D-v))*(m*D//2-(k+1)*v)
                    sums[l]+=up(price*pn,den*g*m*pd)
    def read(name):
        return json.loads(Path(__file__).with_name(name+'.json').read_text())
    def q(x): return Q(x['num'],x['den'])
    four=read('r32_upair')['prices']
    old=read('r31_halfmarks')
    rest=sum(Q(z['units'],old['scale']*(3 if z['regular']==4 else 6))
             for z in old['bins'] if (z['regular'],z['big']) in [(4,1),(5,0)])
    vals=dict(triple=Q(triple,R),four=sum(q(four[k]) for k in ['star','triangle','one_big']),
              r4=Q(sums[0],R),r2=Q(sums[1],R),r1=Q(sums[2],R),other=rest*Q(57,25))
    total=sum(vals.values())
    target=Q(10471,10000)
    if total>=target: raise SystemExit(f'FAIL total {total} >= {target}')
    vals.update(total=total,price=target,prime_floor=1-target/Q(61,50))
    def rat(v): return dict(num=v.numerator,den=v.denominator)
    return dict(tier='Rational upper sums plus elementary paper analysis',
                framework='Half-level full marked sublists, [1/4,1/3] pinning, finite deviation through length five, cap four',
                n=n,m=m,scale=R,prices={k:rat(v) for k,v in vals.items()})
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    args=p.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL mismatch')
    print('PASS',data['prices'])
