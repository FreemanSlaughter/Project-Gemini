"""Quartic matching threshold. --red extends the witness one step."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from collections import Counter
import json,sys
if not __debug__:raise RuntimeError('assertions required')

def rat(x):
    return dict(num=x.numerator,den=x.denominator)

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

ns=[[1,6,21,35],[0,5,18,31],[5,18,31,36]]
w=[871020423,-183291654,7748481,1886040,20412665,-33699015,18721675,-5435325,-5435325,18721675,-33699015,20412665]
den=697363290
def row(j,x):
    return [y*int(k==j) for k in range(3) for y in (1,x,x*x)]+[
      [1,2,0][j]*x**3,[0,1,1][j]*x**3,[1,3,1][j]*x**4]
A=[row(j,x) for j,nodes in enumerate(ns) for x in nodes]
assert [sum(x*y for x,y in zip(col,w)) for col in zip(*A)]==[den]+[0]*11
assert all(y*(-1)**(x+int(j==0))>0 for j,nodes in enumerate(ns) for x,y in zip(nodes,w[4*j:4*j+4]))
cap=1+Q(sum(abs(y)*z for y,z in zip(w,[1]*4+[3]*4+[1]*4)),den)
assert cap==Q(20337104,6836895)<3
polys=[[10000000,-7818353,1120060,-51481,736],[-393473,-363543,37452,-814],
       [770388,-91886,2200],[89335,-3307],[-3437546,1031180,-72215,1403],
       [56062,7035,-608],[3655676,-843351,49541,-833]]
assert all(len(p)+len(k)==5 for p,k in zip(polys,keys))
cert=witness(35,polys)
assert len(cert['cases'])==17
def test36(r):
    return cert['den']+(-1)**r['length']*sum(c*sum(x*36**i for i,x in enumerate(p)) for c,p in zip(r['counts'],polys))
fail=min(test36(r) for r in cert['cases'])
print('cap',cap,'min margin at 36',fail)
assert fail<0
if '--red' in sys.argv:
    assert fail>=0,'extension through 36 has negative density'
data=dict(scope='local quartic only',macro_numerators=L,keys=keys,nodes=ns,weights=w,den=den,cap=rat(cap),witness=cert,red=fail)
p=Path(__file__).with_suffix('.json')
if p.exists():assert json.loads(p.read_text())==json.loads(json.dumps(data))
else:p.write_text(json.dumps(data,indent=2)+'\n')
