"""A soft seventh-length column. Rational replay for s6_twobrackets.md."""
from pathlib import Path
import json,runpy,sys
from math import factorial as fac,comb
from fractions import Fraction as F
assert __debug__
file=Path(__file__).resolve()
base=file.parent
if not (base/'s6_sinecells.py').exists():base=file.parents[3]/'shared'/'tables'
args=sys.argv[1:]
sys.argv=sys.argv[:1]
m=runpy.run_path(str(base/'s6_sinecells.py'))
p,q,add,sub,scale,mul,div,det,encode,out,giant,signed,get,interval,sg=[m[x] for x in
 'p q add sub scale mul div det encode out giant signed get interval sin_giant'.split()]
s,t=m['r']['s'],m['r']['t']
cos=[1,1,-1,-1,-1,-1,1,1]
mass=F(7**28*6**7,fac(7)*fac(27))
def moment(n):
    val=F(n==0)
    for j in range(1,7):
        a,b=4*j,28-4*j
        z=sum(F((-1)**i*comb(b-1,i),2**(a+n+i)*(a+n+i)) for i in range(b))
        val+=(-1)**j*comb(7,j)*z*fac(27)/(fac(a-1)*fac(b-1))
    return mass*val
mom=[moment(n) for n in range(49)]
def row(c):
    def coeff(n):
        if c:
            z=F(sum(v*(2*i+1)**n*cos[(2*i+1-2*n)%8] for i,v in enumerate(c)),2**(n+1)*fac(n))
            return scale((s*p**n,t*q**n),z)
        return scale((p**n,q**n),F(2*(-1)**(n//2)*2**n,fac(n)) if n%2 else 0)
    if c:
        E=get(signed(c)['E'])
        H=lambda k,b:giant(c,k,b)
    else:
        E=(-2*q,-2*p)
        H=sg
    A=sub(H(5,F(1,2)),H(5,F(511,1024)))
    B=H(7,F(1,2))
    err=mass*128*2*(5*q/4)**49/fac(49)
    C=(-err,err)
    for n,v in enumerate(mom):C=add(C,scale(coeff(n),v))
    return [out(x,10**15) for x in (A,B,C,E)]
rows=[row(c) for c in ([1,-1,0],[-1,0,1],None)]
den=det([u[:3] for u in rows])
weights=[out(div(det([[u[3] if i==j else u[i] for i in range(3)] for u in rows]),den),10**4) for j in range(3)]
print(weights)
(x,X),(y,Y),(z,Z)=weights
cap=max(X,Z,Y+Z*(F(7,2)*F(7,12)**6)**4)
assert min(x,y,z)>0 and cap<1178
doc=dict(rows=[list(map(encode,u)) for u in rows],det=encode(den),weights=list(map(encode,weights)),cap=m['r']['rat'](cap))
dst=file.with_suffix('.json')
if '--write' in args:dst.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(dst.read_text())==doc
if '--red' in args:assert cap<1177,'the giant alone exceeds 1177'
print('PASS')
