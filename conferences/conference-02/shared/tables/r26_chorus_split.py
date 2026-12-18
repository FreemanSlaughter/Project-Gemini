"""R26. Last unit of fully marked divisors. Delay recurrence from r26_chorus_width.py."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json,sys
assert __debug__
H=30000
S=10**20
def up(n,d):return (n+d-1)//d
def buchstab():
    # Twice H*S times the integral-equation numerator. Grid chord error <= 3/(8H^2).
    e=up(3*S,8*H**2)
    L=U=2*H*S
    lo=[];hi=[]
    for i in range(H,12*H+1):
        if i>2*H:
            j=i-2*H
            L+=lo[j-1]+lo[j]-2*e
            U+=hi[j-1]+hi[j]+2*e
        lo.append(L//(2*i));hi.append(up(U,2*i))
    return [0]*H+lo,[0]*H+hi,min(lo[-H-1:])-e,max(hi[-H-1:])+e,e
bl,bh,L,U,eps=buchstab()
# rho endpoints from x*rho(x)=integral(x-1,x) of rho. Convex on each mesh cell.
# r''<=2 on open cells. Trapezoidal overprice <= 1/(4H^2) per unit.
def dickman():
    e=up(S,2*H)
    hi=[S]*(H+1);lo=hi[:]
    a=b=H*S
    for i in range(H+1,16*H+1):
        j=i-H
        lo.append(max(0,(2*a-lo[j]-e)//(2*i-1)))
        hi.append(up(2*b-hi[j],2*i-1))
        a+=lo[i]-lo[j];b+=hi[i]-hi[j]
        assert lo[i]<=hi[i]
    return lo,hi
lo,hi=dickman()
def rat(x):return dict(num=x.numerator,den=x.denominator)
def load(name,key):
 d=json.loads(Path(__file__).with_name('r26_chorus_'+name+'.json').read_text())['rationals'][key]
 return Q(d['num'],d['den'])
required=load('eighteen','required_R_lo_1997_100')
fee=load('width','rounded126')
loss=fee-required
assert loss<Q(587866,10**9)
assert Q(561459482,10**9)<Q(L,S)<Q(U,S)<Q(561459485,10**9)
# log 6 = 2 atanh(5/7); ln(w-1) = ln 6 + ln(1-h), h=(s-4.2)/50.4
x=Q(5,7)
base=2*sum(x**(2*j+1)/(2*j+1) for j in range(75))
lc=int(S*base);hc=int(S*(base+2*x**151/(151*(1-x*x))))+1
def logloss(j,upper):
    d=H*252//5
    # sum h^i/i via Horner; upper bound 1/9 / (1-h) <= 1/8 for h<=1/50
    assert 50*j<=d
    val=S//8 if upper else 0
    for i in range(8,0,-1):
        val=up(S,i)+up(j*val,d) if upper else S//i+j*val//d
    return up(j*val,d) if upper else j*val//d
def point(j):
    i=H*21//5+j
    v=63*H-i
    # endpoints of the excess and deficit prices, before reciprocal densities
    low=min(bl[i],bl[i+1])-eps
    high=max(bh[i],bh[i+1])+eps
    a=lo[i+1-H];b=hi[i-H]
    def interval(d,e):
        return 2*(a+min(d*i,d*(i+1))//H),2*(b+up(max(e*i,e*(i+1)),H))
    omin,omax=interval(low-U,high-L)
    emin,emax=interval(L-high,U-low)
    assert min(omin,emin)>0
    # w=v/(8.4H), over this s cell
    p=5*(v-1)//42;q=up(5*v,42)
    wl=min(bl[p:q+1])-eps;wh=max(bh[p:q+1])+eps
    # densities scaled by S
    rlo=lo[q-H]*H//q;rhi=up(hi[p-H]*H,p)
    oddlo=5*(wl+rlo)//84;oddhi=up(5*(wh+rhi),84)
    evenlo=5*(wl-rhi)//84;evenhi=up(5*(wh-rlo),84)
    twolo=(lc-logloss(j+1,True))*H//v;twohi=up((hc-logloss(j,False))*H,v-1)
    assert 0<twolo<=twohi<evenlo
    return emin*twolo,emax*twohi,omin*oddlo,omax*oddhi,emin*evenlo,emax*evenhi
D=S*S*H
acc=[0]*6;rows={}
for j in range(H):
    acc=[a+b for a,b in zip(acc,point(j))]
    if (j+1)%30==0:
        rows[(j+1)//30]=[Q(a,D) for a in acc]
for n in [500,516,517,518,1000]:
 print(n,[round(float(x),11) for x in rows[n]])
# Larger-factor window v in [56.8,58.8], both factors above 12.6.
# log(v/12.6-1) >= .022v by concavity and positive endpoint series.
slope=Q(22,1000)
for v in (Q(284,5),Q(294,5)):
    z=1-Q(126,5)/v
    assert 2*sum(z**(2*j+1)/(2*j+1) for j in range(16))>v*slope
area=0
for i in range(126000,186000):
    diff=L-max(bh[i],bh[i+1])-eps
    par=2*(lo[i+1-H]+min(i*diff,(i+1)*diff)//H)
    assert par>0
    area+=par
balanced=slope*area/(S*H)
assert balanced>Q(59308,10**8)
assert rows[516][1]<loss<rows[517][0]
two,_,odd,_,even,_=rows[1000]
assert two>Q(758541,10**9) and odd>Q(840202,10**9) and even>Q(830339,10**9)
if '--red' in sys.argv:assert rows[516][0]>loss,'last .516 misses the deficit budget'
if '--red-budget' in sys.argv:assert balanced>Q(6,10000),'this bound misses a .0006 loss budget'
def pack(row):
    return {s:rat(t) for s,t in zip(('two_lo','two_hi','odd_lo','odd_hi','even_lo','even_hi'),row)}
gate=dict(loss=loss,two=two-loss,odd=odd-loss,even=even-loss,two_and_odd=two+odd-loss,all_marked=even+odd-loss,balanced_price_lower=balanced,balanced=balanced-loss)
for k,v in gate.items():print(k,float(v))
doc=dict(scope='Necessary ordinary discrepancies in CB24 030 comparison under R26 I1 021 free ceiling. Prices are directional independent linear-sieve bounds.',mesh=H,scale=S,units='thousandths of log_y for row keys',rows={str(j):pack(rows[j]) for j in (500,516,517,1000)},rationals={k:rat(v) for k,v in gate.items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(dest.read_text())
