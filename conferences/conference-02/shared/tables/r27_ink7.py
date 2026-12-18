from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import runpy,sys,json
base=Path(__file__).resolve()
v=runpy.run_path(str(base.with_name('r27_rough9_3mode_verify.py')))
c=[2,-1,-1]
q=[F(0),F(0)]
for r in range(4):
    a=F(r,7)
    terms=[(-1)**r*comb(7,r)*u for u in v['g_iv'](a,a,c)]
    q[0]+=min(terms)
    q[1]+=max(terms)
vol=F(2,9)**6/factorial(6)*9**7/(3*factorial(7))
var=F(2,9)**2*(F(2,8)-F(1,7))
L=9*v['PI'][1]**2
err=L/2*sum(comb(5,r-1) for r in range(1,5))*var
ab=vol*(max(map(abs,q))+err)
cp=vol*(max(0,q[1])+err)
print(q,vol,var,ab*1000000//1,cp*1000000//1,flush=True)
_,sup,e3,_,_=v['integrate_k_adaptive'](3,F(9),c,F(1,2000),F(0),F(1,256))
_,_,e5,p5,_=v['integrate_k_adaptive'](5,F(9),c,F(1,2000),F(1,100000),F(1,128))
assert sup<0
ratio=(v['g_iv'](F(0),F(0),c)[0]+e3+e5-ab)/(p5+cp)
print(ratio*1000000//1,flush=True)
assert ab<F(1,1000) and ratio>(100 if '--red' in sys.argv else 66)
data={k:dict(num=x.numerator,den=x.denominator) for k,x in dict(qlo=q[0],qhi=q[1],volume=vol,variance=var,L=L,abs7=ab,pos7=cp,e3=e3,e5=e5,pos5=p5,ratio=ratio).items()}
out=base.with_suffix('.json')
if '--write' in sys.argv: out.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(out.read_text())==data
