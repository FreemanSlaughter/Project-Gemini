"""R27 I2. Positive split and transfer excesses for the actual R26 029 paths."""
import json,sys
from pathlib import Path
from math import factorial,comb
from fractions import Fraction as Q
assert __debug__
root=Path(__file__).resolve().parent
def load(name):
    path=root/(name+'.json')
    return json.loads((path if path.exists() else root.parents[1]/'shared/tables'/path.name).read_text())
def read(x):return Q(x['num'],x['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
cub,ex,rr=map(load,['r27_cubic','r27_excess','r26_reroute'])
K1,K2,U,c,b=(read(cub[k]) for k in ['K1','K2','U','c','b'])
R,logs=[list(map(read,cub[k])) for k in ['R','logs']]
base=read(ex['base'])
a,d=[list(map(read,ex[k])) for k in ['alpha','beta']]
# Use smaller K1,K2 in the first prefix bin. Terms in later bins are unchanged.
a[0]=(Q(555,100)*Q(409,100)+Q(255,100))*2*R[1]/121
# All quantities measured per endpoint, in D(s) units. A transfer threshold is 2g.
tr=(16*K2+8*K1)*R[1]+14*K1*R[2]+24000*R[6]+Q(1,10**70)
v=[16*K1*R[j] for j in range(2,6)]+[Q(0)]
def cost(ks):
    sc=base
    tc=tr
    split=[]
    move=[]
    moments=[]
    for j,k in enumerate(ks):
        t=j+2
        assert k*t<=45
        l=logs[t-1]
        mass=c*(l**k+b*k*(t-1)*l**(k-1))/factorial(k)
        sc+=a[j]*(k+1)+d[j]*comb(k+1,2)
        tc+=v[j]*k
        sigma=a[j]+d[j]*(k+1)
        for m in range(60):
            assert comb(m+2,2)<=comb(k+1,2)+(k+1)*comb(m,k)
            assert m+1<=k+comb(m,k)
        split.append(sigma*mass)
        move.append(v[j]*mass)
        moments.append(mass)
    return sc,tc,split,move,moments
ks=[5,6,9,9,7]
sc,tc,split,move,moments=cost(ks)
price=U*(sum(split)+sum(move))
rs,rt,sp,mv,_=cost([4]+ks[1:])
red=U*(sum(sp)+sum(mv))
unit=rr['unit']
orig=Q(rr['rows'][-1]['upper'],unit)
budget=read(rr['target'])-orig
assert read(rr['rows'][-1]['g'])==Q(38,1000)
assert budget==Q(38170,unit)
def ceil(x):return -(-x//1)
print('centers (millionths)',ceil(sc*10**6),ceil(tc*10**6))
print('split, transfer, sum, budget, red in 1e-11',*(ceil(x*unit) for x in (U*sum(split),U*sum(move),price,budget,red)))
assert sc<Q(1,2) and tc<Q(76,1000)
assert rs<Q(1,2) and rt<Q(76,1000)
assert (red if '--red' in sys.argv else price)<budget,'path budget'
out=dict(scope='Nonnegative nested signed cubic, continuum tagged strip. R26 029 local split plus all transfer excesses counted separately.',
    ks=ks,unit=unit,**{k:rat(x) for k,x in dict(base=base,transfer_base=tr,U=U,
    split_center=sc,transfer_center=tc,split_charge=U*sum(split),transfer_charge=U*sum(move),
    price=price,budget=budget,red=red,original=orig,combined=orig+price,target=read(rr['target'])).items()},
    **{k:list(map(rat,x)) for k,x in dict(alpha=a,beta=d,v=v,moments=moments,split=split,move=move).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(dest.read_text())==out
