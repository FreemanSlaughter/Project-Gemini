"""Full marks. Rational radial and angular bounds through length eleven."""
from fractions import Fraction as Q
from math import factorial,comb
from pathlib import Path
import json,argparse

R=10**30
def up(p,q):
    assert p>=0 and q>0
    return (p+q-1)//q

def radial(red):
    n=96 if red else 6000
    # s=i/n, u=s*(3+j)/6, j=1,3. A=integral (3/2)*s/(bc) ds
    out=[]
    for j in [1,3]:
        total=sum(up(54*i*R,(3*n-(3+j)*i)*(3*n-(3-j)*i)) for i in range(1,n//(4 if j==1 else 6)+1))
        cost=Q(total,R)+Q(377,500)*Q(j*j,36)
        if cost>=Q(297,1000):
            raise SystemExit(f'FAIL radial j={j}, {cost} >= 297/1000')
        out.append(cost)
    return out

def angular():
    # integrate y on dyadic blocks [2^j,2^(j+1)], j=-36,...,4
    # e^-32 < 2^-32 and E1(32)<=e^-32/32
    n=2048
    Ehi=up(R,32*2**32); Elo=0
    J={l:0 for l in [2,4,6]}
    K={l:0 for l in J}
    for j in range(4,-37,-1):
        # y = i/h
        h=n>>j if j>=0 else n<<(-j)
        # Bound exp(-1/h) via alternating series through terms 8,9.
        d=factorial(9)*h**9
        a=sum((-1)**t*(factorial(9)//factorial(t))*h**(9-t) for t in range(9))
        lo=(a-1)*R//d; hi=up(a*R,d)
        start=R
        lower=[start]; upper=[start]
        for i in range(2*n):
            lower.append(lower[-1]*lo//R)
            upper.append(up(upper[-1]*hi,R))
        for i in range(2*n-1,n-1,-1):
            low=lower[i+1]; high=upper[i]
            Ehi+=up(high,i)
            for l in J:
                J[l]+=up(high*(R-low)*Ehi**l,h*factorial(l)*R**(l+1))
                K[l]+=low**2*(R-high)*(h+i)*Elo**(l-1)//(6*h*h*factorial(l-1)*R**(l+1))
            Elo+=low//(i+1)
    # Below eta, E1(y) <= Ehi/R + log(eta/y)
    for l in J:
        tail=Q(1,2**72)*sum(Q(Ehi,R)**i/(factorial(i)*2**(l-i+1)) for i in range(l+1))
        J[l]=Q(J[l]+up(tail.numerator*R,tail.denominator)+up(R,2**32),R)
        K[l]=Q(K[l],R)
    return J,K

def extras():
    # All additional regular cells with at most one tiny through length 11.
    N=360
    L=N//12
    counts={(6,1):0,(8,1):0,(7,0):0,(8,0):0,(9,0):0,(10,0):0}
    def rec(k,last,run,low,prod,slack):
        if k in (6,8) and slack>4*L:
            counts[k,1]+=up(R*3,12*prod)
        if 7<=k<=10 and slack<L+k:
            counts[k,0]+=up(R,prod)
        if k==10: return
        for x in range(last,min(3*L,slack)):
            if any(i+x>=3*L and i+x+j+1<=4*L for i,j in low): continue
            new=low+[(i+x,j+1) for i,j in low if i+x<3*L]
            nr=run+1 if x==last else 1
            rec(k+1,x,nr,new,prod*x*nr,slack-x)
    rec(0,L,0,[(0,0)],1,N)
    return sum(Q((18*(r-1) if b else 9*2**r)*price,R) for (r,b),price in counts.items())

def check(red):
    a,b=Q(297,1000),Q(377,500)
    r=radial(red)
    J,K=angular()
    root=Path(__file__).resolve().parent
    old=json.loads((root/'r32_seven.json').read_text())['prices']
    def q(v): return Q(v['num'],v['den'])
    prices={'inherited':sum(q(old[k]) for k in ['small','big','nobig','onebig','tiny'])}
    mesh=json.loads((root/'r31_halfmarks.json').read_text())
    prices['extra']=extras()+sum(Q(15*2**(v['regular']+v['big'])*v['units'],4*mesh['scale'])
             for v in mesh['bins'] if v['regular']+v['big']>=8)
    prices['m2']=a-b/18
    for l in J:
        prices[f'm{l+2}']=2**(l+2)*(a*J[l]-b*K[l]/(8 if l==2 else 4))
    total=sum(prices.values())
    units={k:up(v.numerator*10**6,v.denominator) for k,v in prices.items()}
    floors={}
    for length,cap in [(7,889000),(9,1055000),(11,1210000)]:
        subtotal=sum(x for k,x in units.items() if not k.startswith('m') or int(k[1:])+2<=length)
        if subtotal>=cap: raise SystemExit('FAIL subtotal')
        floors[str(length)]={'micro':subtotal,'budget':cap,'prime_floor_micro':10**6-4*cap//5}
    target=Q(121,100)
    if total>=target: raise SystemExit(f'FAIL total {total} >= {target}')
    def rat(v): return {'num':v.numerator,'den':v.denominator}
    return dict(tier='Elementary analysis and rational enclosures',framework='Full half-level sublist marks, pinning [1/4,1/3], finite deviations through length eleven, cap four',
                millionths=units,floors=floors,radial=[rat(x) for x in r],angular={str(l+2):{'J':rat(J[l]),'K':rat(K[l])} for l in J},
                prices={k:rat(v) for k,v in dict(**prices,total=total,target=target,floor=1-Q(4,5)*target).items()})
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--write',action='store_true')
    cli.add_argument('--red',action='store_true')
    args=cli.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL mismatch')
    print('PASS',data['prices'])
