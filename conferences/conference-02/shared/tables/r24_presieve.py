"""Replay the presieved sign budgets beside r24_phi5_continuum.json and r24_sevencap.json."""
from fractions import Fraction as F
from pathlib import Path
from math import prod
import json,sys
root=Path(__file__).parent
def read(name):return json.loads((root/(name+'.json')).read_text())
def f(x):return F(int(x['num']),int(x['den']))
def rat(x):return dict(num=x.numerator,den=x.denominator)
phi=read('r24_phi5_continuum')
log2=f(phi['log2_hi'])
rows=[]
for r in phi['rows']:
    def v(k):return f(r[k])
    main=4*v('M_lo')-3*v('nA_hi')-v('nB_hi')+v('pAA_lo')-v('pAB_hi')
    rhs=main-4*v('tail_hi')
    assert rhs==5*v('P_lo')+4*log2-2*v('tail_hi')
    rows.append(dict(t=r['t'],ordinary_lo=rat(main),tail_hi=rat(v('tail_hi')),combined_lo=rat(rhs)))
    if r['t']=='10/1':
        assert rhs==F(3137962308806,10**12)
        assert (rhs-F(313,100))/5>F(15,10000)
        assert rhs-F(314,100)<0
        assert (rhs-2*F(113,50)*log2-F(1,250))/5>F(18,100000)
        assert rhs-2*F(227,100)*log2<0
    if r['t']=='52/5':
        assert (rhs-4*log2-F(3,100))/5>F(15,10000)
seven=read('r24_sevencap')
row=next(r for r in seven['rows'] if r['t_milli']==9330)
net=F(4*row['floor']-3*row['fee_hi'],4*seven['scale'])
assert net- F(37,120)*F(6,1000)>F(49,10**6)
assert net- F(37,120)*F(62,10000)<0
primes=[2,3,5,7,11,13,17,19,23]
V=prod(1-F(1,p) for p in primes)
Vp=prod(1-F(1,p-1) for p in primes[1:])
SS=2*prod(1-F(1,(p-1)**2) for p in primes[1:])
assert Vp==SS*V and Vp!=SS*2*V
# Arbitrary synthetic signed inputs for a transition from z=3 to y=7.
def factor(n):
    out=[]
    for p in range(2,n+1):
        if p*p>n:break
        while not n%p:
            out.append(p);n//=p
    return out+[n] if n>1 else out
def w(ps):return sum((p%13)-6 for p in set(ps) if 7<p<=97)
def e(n):return (37*n+13)%61-30
A=H=J=R=bad=0
for n in range(1001,4001):
    ps=factor(n)
    val=e(n)*(4-w(ps))
    sign=e(n)*(-1)**len(ps)
    if ps[0]>3:A+=val; H+=sign
    if ps[0]>7:R+=val-sign
for p in [5,7]:
    for m in range(1000//p+1,4000//p+1):
        ps=factor(m)
        if ps[0]<p:continue
        val=e(p*m)*(4-w(ps)+(-1)**len(ps))
        J+=val
        if ps[0]>p:bad+=val
assert A-H-J==R and A-H-bad!=R
data=dict(rows=rows,log2_hi=rat(log2),nine33_net=rat(net),local=dict(primes=primes,V=rat(V),Vp=rat(Vp),ratio=rat(SS)),split=dict(A=A,H=H,J=J,R=R,red_strict=bad))
print(data)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(path.read_text())
