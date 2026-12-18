"""Rational certificate for the cap-four bound through length thirteen."""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial as F, comb
import argparse,json

R=10**40
C=[27412,40471,-465650,1159310,-1191923,443341]
def up(p,q): return -(-p//q)

def radial(red):
    c=C[:]
    if red: c[0]-=200
    n=1800
    B=sum(abs(v)*2*i*(2*i-1) for i,v in enumerate(c))
    least=None
    for j in range(n+1):
        # h=n/d, x=(n+j)/d, y=(n-j)/d
        d=max(4*n,3*(n+j))
        b=1; t=1; a=0
        for k in range(20):
            a+=up(6*n*n*b*R,(k+2)*d**(k+2))
            t*=n-j
            b=b*(n+j)+t
        a+=up(R,3**20)
        p=sum(v*j**(2*i)*n**(10-2*i) for i,v in enumerate(c))
        gap=Q(p,10**5*n**10)-Q(a,R)-Q(B,8*10**5*n*n)
        if gap<=0: raise SystemExit(f'FAIL radial at {j}/{n}: {gap}')
        if least is None or gap<least: least=gap
    return least

def prod(a,b,hi):
    return [(sum(a[j]*b[k-j] for j in range(k+1))+(R-1 if hi else 0))//R for k in range(6)]

def node(i,h,lo,hi,elo,ehi,upper):
    # Arrays in even powers, odd series shifted down one.
    plus=1 if upper else 0
    e=hi if upper else lo
    def div(a,b): return (a+(b-1 if upper else 0))//b
    t=e
    acc=t
    ev=[ehi if upper else elo]; od=[]
    for k in range(1,12):
        if k%2: od.append(div(acc,k))
        else: ev.append(div(acc,k))
        t=div(t*i,h*k)
        acc+=t
    f=[];g=[]
    for k in range(6):
        f.append(div(e*i**(2*k),h**(2*k)*F(2*k+1)))
        num=sum(i**a*h**(2*k-a)*(F(2*k)//F(a)) for a in range(2*k+1))
        den=h**(2*k)*F(2*k)
        g.append(max(0,div(R*den-(lo if upper else hi)*num,den*(2*k+1))))
    z=prod(f,g,plus)
    w=z
    out=z[:]
    v=prod(ev,ev,plus);u=prod(od,od,plus)
    for j in range(1,5):
        z=prod(z,v,plus); w=prod(w,u,plus)
        out.extend(z);out.extend([0]*j+w[:6-j])
    return out

def moments():
    n=256
    elo=0;ehi=up(R,64*2**64)
    bottom=[0]*54;top=[0]*54
    for j in range(5,-41,-1):
        h=n*4>>j if j>=0 else n*4<<(-j)
        den=F(21)*h**21
        num=sum((-1)**k*(F(21)//F(k))*h**(21-k) for k in range(21))
        a=(num-1)*R//den; b=up(num*R,den)
        low=[R];high=[R]
        for i in range(8*n):
            low.append(low[-1]*a//R)
            high.append(up(high[-1]*b,R))
        for i in range(8*n,4*n-1,-2):
            if i<8*n:
                err=up(16*R,i**5)
                elo+=sum(low[i+l]*w//(3*(i+l)) for l,w in enumerate((1,4,1)))-err
                ehi+=sum(up(high[i+l]*w,3*(i+l)) for l,w in enumerate((1,4,1)))+err
                elo=max(elo,0)
            weight=1 if i in (4*n,8*n) else (4 if i%4 else 2)
            lb=node(i,h,low[i],high[i],elo,ehi,False)
            ub=node(i,h,low[i],high[i],elo,ehi,True)
            for l in range(54):
                bottom[l]+=2*weight*lb[l]//(3*h)
                top[l]+=up(2*weight*ub[l],3*h)
    eps=Q(26**4,24*n**4)
    # Unified absolute tail for each raw coefficient before factorial division.
    tail=Q(3003,2**80)*sum(Q(comb(8,i)*41**(8-i)*F(i),2**(i+1)) for i in range(9))+Q(3003*11*64**10,F(10))*Q(3,8)**64
    def bounds(k):
        return Q(bottom[k],R)/(1+eps),(Q(top[k],R)+tail)/(1-eps)
    prices=[]; entries=[]
    for j in range(5):
        values=[]
        for l in range(6):
            x,y=bounds(max(0,2*j-1)*6+l)
            if j:
                u,v=bounds(12*j+l)
                x-=v/2; y-=u/2
            mul=Q(2**(2*j+2) if j else 2,F(2*j)*(2*l+1))
            values.append((mul*x,mul*y))
        total=sum(c*(hi if c>0 else lo) for c,(lo,hi) in zip(C,values))/10**5
        prices.append(up(total.numerator*10**6,total.denominator))
        entries.append([[int(lo*R//1),int(-(-hi*R//1))] for lo,hi in values])
    return prices,entries

def other():
    n=1200
    s=0
    for i in range(n//12,n//4):
        for j in range(max(i,n//3-1-i),n//4):
            for k in range(j,min(n//4,2*n//3-i-j)):
                den=i*j*k*max(n//3,n-i-j-k-3)*(6 if i==k else (2 if i==j or j==k else 1))
                s+=up(R*(n+24*(i+j+k+3-n//2)),4*den)
    return Q(s,R)
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
def check(red):
    gap=radial(red)
    prices,entries=moments()
    new=other()
    root=Path(__file__).resolve().parent
    old=json.loads((root/'r32_eleven.json').read_text())['millionths']
    mesh=json.loads((root/'r31_halfmarks.json').read_text())
    prev=Q(5,4)*Q(next(row['units'] for row in mesh['bins'] if (row['regular'],row['big'])==(3,1)),mesh['scale'])
    fixed=old['inherited']+old['extra']+up((new-prev).numerator*10**6,(new-prev).denominator)
    prices_by_length={}
    for j,limit in enumerate([810000,960000,1100000,1240000],start=1):
        price=fixed+sum(prices[:j+1])
        if price>=limit: raise SystemExit(f'FAIL budget {price} >= {limit}')
        prices_by_length[str(2*j+5)]=dict(price=rat(Q(price,10**6)),limit=rat(Q(limit,10**6)),floor=rat(1-Q(4*limit,5*10**6)))
    return dict(tier='Exact rational quadrature with elementary analysis',
                framework='Full half-level marked sublists, [1/4,1/3] pinning, finite deviations through length thirteen, cap four',
                poly=C,den=10**5,minimum_gap=rat(gap),n=256,moment_scale=R,moments=entries,
                old_three=rat(prev),new_three=rat(new),fixed_micro=fixed,angular_micro=prices,
                through=prices_by_length)
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--write',action='store_true')
    cli.add_argument('--red',action='store_true')
    args=cli.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL mismatch')
    print('PASS',data['fixed_micro'],data['angular_micro'],data['through'])
