from collections import defaultdict
from itertools import permutations
from math import factorial as fac, prod,comb,lcm
from fractions import Fraction as Q
from pathlib import Path
import json
def shapes(doc):
    # G_a(x)=G(x) 1_{sum x<=a}; J(a,b)=sum C[n,r] a^(n-r)(b-a)^r
    groups=[(set(permutations(a)),c) for a,c in zip(doc['basis'],doc['coeff']) if c]
    bs=[(v,c) for orb,c in groups for v in orb]
    D=fac(26)*lcm(*range(1,12))**2
    I=defaultdict(int)
    J=defaultdict(int)
    for orbit,x in groups:
        a=next(iter(orbit))
        for b,y in bs:
            n=6+sum(a)+sum(b)
            w=x*y*len(orbit)*prod(fac(i+j) for i,j in zip(a,b))
            I[n-1]+=w*(D//fac(n-1))
            for i,j in zip(a,b):
                v=w*(D//((i+1)*(j+1)*fac(n)))*(i+j+1)*(i+j+2)
                for r in range(j+2):
                    J[n,r]+=v
                    v,rem=divmod(v*(j+1-r)*(n-r),(r+1)*(i+j+2-r))
                    assert not rem
    norm=sum(I.values())
    assert Q(sum(v for (n,r),v in J.items() if r==0),norm)==Q(doc['M']['num'],doc['M']['den'])
    return I,J,norm
from runpy import run_path
import sys

# alpha_i, c_i in thousandths
ROWS = {532:(17,[80,41,28],[913,906,882]),
        540:(15,[78,40,28],[916,909,885]),
        700:(13,[69,36,24],[934,927,899])}

def run(p):
    I,J,norm=shapes(json.loads((p/'r22orbit5_10.json').read_text()))
    assert norm>0
    dep=run_path(str(p/'verify_buchstab.py'))
    odd=dict(dep['coefficients'](ROWS))
    down=lambda x:Q(x*10**12//1,10**12)
    up=lambda x:-down(-x)
    f=[down(dep['sieve_bounds'](i,2,22)[0]) for i in [20,13,11,10]]
    F=up(dep['sieve_bounds'](12,2,22)[2])
    out={}
    for t,(b,aa,cc) in ROWS.items():
        R=Q(1,4)-Q(1,10**8)
        r=1-Q(20,t)
        assert 2*R*r+Q(10,t)<Q(1,2) and 2*R+Q(12,t)<1
        def mass(x):return sum(c*x**n for n,c in I.items())/norm
        def mixed(x):return R*sum(c*r**(n-l)*(x-r)**l for (n,l),c in J.items())/norm
        W=mass(r)
        low=f[0]*mixed(r)
        cost=Q(0)
        last=r
        for i,end in enumerate([1-Q(6,t),1-Q(2,t),Q(1)]):
            a,c=Q(aa[i],1000),Q(cc[i],1000)
            assert R*(r+end)+Q([13,11,10][i],2*t)<Q(1,2)
            v=mass(end)-mass(last)
            cross=mixed(end)-mixed(last)
            A=a*mass(r)+c*c*v/(4*a)
            assert v>0 and cross>0 and A>0
            W+=c*c*v
            low+=f[i+1]*(A+2*c*cross)
            cost+=A
            last=end
        good=sum(odd[t][:b:2])/(2*t)
        L,U,H=down(low),up(F*(cost+W)),down(good*W)
        gap=L+H-U
        print(t,b,*[int(v*10**12) for v in (L,H,U,gap)],flush=True)
        assert gap>0 and L+H-up(F*(cost+W+Q(1,1000)))<0
        for key,val in dict(lower=L,good=H,upper=U,gap=gap,W=W,price=cost,b=Q(b)).items():
            out[f'{t}_{key}']=dict(num=str(val.numerator),den=str(val.denominator))
    return dict(tier='Exact integer and rational calculations',
                framework='Paper 03, three shells and direct odd counts. Analytic estimates are inputs.',
                rationals=out)
if __name__=='__main__':
    data=run(Path(__file__).resolve().parent)
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(data,indent=2)+'\n')
