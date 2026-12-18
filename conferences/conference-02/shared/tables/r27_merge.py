"""Sharp local thresholds for single and unrestricted mergers. --red adds the third pair."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from collections import Counter
import json,sys
if not __debug__:raise RuntimeError('assertions required')

def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def dual(n,ns,weights,den,target):
    # Each aggregate is alpha*P plus a shared quadratic term and a free affine part.
    m=2 if n==19 else 3
    def row(g,x):
        b=[0,0,m*x*x,0,1,x,x*x,0,0,0]
        if g==0:return [1,x,x*x,x**3,0,0,0,0,0,0]
        if g==1:
            b[3]=3*x**3 if n==19 else 6*x**3
            return b
        return [0,0,0,(1 if n==19 else 3)*x**3,0,0,x*x,1,x,0]
    A=[row(i//3,x) for i,x in enumerate(ns)]
    assert [sum(a*y for a,y in zip(col,weights)) for col in zip(*A)]==[den]+[0]*9
    assert all(w*(-1)**(x+int(i<3 or (n==20 and i>=6)))>0 for i,(w,x) in enumerate(zip(weights,ns)))
    costs=[1]*3+([3]*3+[1]*3 if n==19 else [6]*3+[3]*3)
    cap=1+Q(sum(abs(w)*y for w,y in zip(weights,costs)),den)
    assert cap==target<3
    return dict(n=n,nodes=ns,weights=weights,den=den,cap=rat(cap))

def subsets(ls):
    for k in range(len(ls)+1):
        yield from combinations(ls,k)

def parts(n):
    if n==0:
        yield ()
        return
    for ls in parts(n-1):
        yield ls+(1<<(n-1),)
        for i,b in enumerate(ls):
            yield ls[:i]+(b+(1<<(n-1)),)+ls[i+1:]

L=[1000*x+2**i for i,x in enumerate([23,25,44,46,47,70])]
mass=[sum(x for i,x in enumerate(L) if mask>>i&1) for mask in range(64)]
assert len(set(mass))==64 and all(abs(2*x-sum(L))*15>sum(L) for x in mass)
assert all(15*mass[i]<7*sum(L) for i in range(64) if i.bit_count()<=2)
assert len(set(parts(6)))==203
keys=[(),(1,),(1,1),(1,1,1),(2,),(1,2),(3,)]
def incidence(ls):
    cnt=Counter(tuple(sorted(x.bit_count() for x in u)) for u in subsets(ls) if 2*mass[sum(u)]<sum(L))
    assert set(cnt)<=set(keys)
    return tuple(cnt[k] for k in keys)

def witness(n,polys):
    scale=polys[0][0]
    rows=Counter()
    for ls in parts(6):
        if n==19 and (len(ls)<4 or max(x.bit_count() for x in ls)>2):continue
        rows[(len(ls),incidence(ls))]+=1
        for u in subsets(ls):
            if 2*mass[sum(u)]<sum(L):
                rows[(len(u)+1,incidence(u))]+=1
    def num(v,t):
        return sum(c*sum(x*t**j for j,x in enumerate(p)) for c,p in zip(v,polys,strict=True))
    cases=[]
    for (k,v),mult in sorted(rows.items()):
        margins=[scale+(-1)**(t+k)*num(v,t) for t in range(n+1)]
        assert min(margins)>=0
        cases.append(dict(length=k,counts=v,multiplicity=mult,margins=margins))
    density=1+Q(num(incidence(tuple(1<<i for i in range(6))),0),scale)
    assert density>3
    print(n,len(cases),density)
    return dict(N=n,den=scale,polynomials=polys,density=rat(density),cases=cases)

coarse=witness(18,[[5000,-4135,602,-22],[-178,-204,16],[305,-38],[174],[-1902,592,-34],[168,4],[290,18,-2]])
partial=witness(19,[[10000,-7979,1128,-40],[-342,-390,30],[554,-71],[385],[-3818,1106,-59],[448,-18],[0]])
d19=dual(19,[1,6,18,0,5,14,5,14,19],[43848,-6783,-175,1836,-2856,1020,-1020,2856,-1836],36890,Q(7896,2635))
d20=dual(20,[1,6,17,0,5,16,4,15,20],[11220,-2040,60,187,-272,85,-85,272,-187],9240,Q(104,35))
def extra(t):
    a,_,_,_,e,_,_=partial['polynomials']
    return 10000-(-1)**t*sum(x*t**i for p in [a,e,e,e] for i,x in enumerate(p))
gaps=[extra(t) for t in range(20)]
assert min(gaps)<0
print('third pair',min(gaps),gaps.index(min(gaps)))
if '--red' in sys.argv:
    assert min(gaps)>=0,'third merged pair gives negative density'
data=dict(scope='local coarsenings only',macro_numerators=L,keys=keys,duals=[d19,d20],witnesses=[coarse,partial],red=gaps)
p=Path(__file__).with_suffix('.json')
if p.exists():assert json.loads(p.read_text())==json.loads(json.dumps(data))
else:p.write_text(json.dumps(data,indent=2)+'\n')
