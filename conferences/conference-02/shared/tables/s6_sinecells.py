"""Three cells for the projected differences on 1,3,5 with S2. Run beside r30_converse.py."""
from fractions import Fraction as F
from math import factorial as fac
from pathlib import Path
import runpy, sys, json
assert __debug__
path=Path(__file__).resolve()
src=path.with_name('r30_converse.py')
if not src.exists(): src=Path('../../shared/tables/r30_converse.py')
r=runpy.run_path(str(src))
p,q,add,sub,scale,mul,div,det,encode,out,giant,signed,get,interval,beta=[r[x] for x in
 'p q add sub scale mul div det encode out giant signed get interval beta'.split()]
def sin_giant(k,b):
    e=[F(1)]+[F(0)]*(k-2)
    total=interval(0)
    for n in range(1,49):
        if n%2:
            a=F(2*(-1)**(n//2)*2**n,fac(n))
            total=add(total,scale(mul((p**n,q**n),beta(n,b)),a*e[-1]))
        for j in range(k-2,0,-1):e[j]+=e[j-1]/n
    rem=4*(2*q*b)**49/(fac(49)*(1-b))
    return add(total,(-rem,rem))
def sin_total(k):
    a=[F(1)]+[F(0)]*20
    for _ in range(k):
        a=[sum(a[j-i]/(2*i+1) for i in range(j+1)) for j in range(21)]
    total=interval(0)
    for n,t in enumerate(a):
        power=2*n+k
        total=add(total,scale((p**power,q**power),t*(-1)**(k//2+n)*2**k/(fac(k)*fac(power-1))))
    # For n>=21, at most (n+1)^(k-1) compositions, majorant ratio < 1/2.
    rem=2*22**(k-1)*2**k*q**(42+k)/(fac(k)*fac(41+k))
    assert F(23,22)**(k-1)*q*q/((42+k)*(43+k))<F(1,2)
    return add(total,(-rem,rem))
def row(c):
    if c:
        data=signed(c)
        E,G,T,H=[get(data[key]) for key in ('E','G','3','5')]
        cell=lambda k,b:giant(c,k,b)
    else:
        E,G,T,H=(-2*q,-2*p),interval(0),sin_total(3),sin_total(5)
        cell=sin_giant
    A=sub(cell(5,F(1,2)),cell(5,F(15,32)))
    B=cell(7,F(1,2))
    C=sub(sub(sub(sub(E,G),T),H),B)
    return [out(z,10**13) for z in (A,B,C,E)]
matrix=[row(c) for c in ([1,-1,0],[-1,0,1],None)]
den=det([u[:3] for u in matrix])
boxes=[out(div(det([[u[3] if i==j else u[i] for i in range(3)] for u in matrix]),den),1000) for j in range(3)]
print('Weights',boxes)
doc=dict(rows=[list(map(encode,u)) for u in matrix],den=encode(den),weights=list(map(encode,boxes)))
if '--write' in sys.argv:path.with_suffix('.json').write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.with_suffix('.json').read_text())==doc
assert all(0<l<=h<(1500 if '--red' in sys.argv else 1530) for l,h in boxes),'cap missed'
