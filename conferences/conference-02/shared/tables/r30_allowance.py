"""Strict band budgets for four, six and eight frequencies."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
assert __debug__
base=Path(__file__).resolve()
def rat(x):return dict(num=x.numerator,den=x.denominator)
def q(x):return F(x['num'],x['den'])
def read(tag):return json.loads(base.with_name('r30_joint_'+tag+'.json').read_text())
doc={}
for j,t in zip(('4','6','8'),(223,235,237)):
    a=read('low')[j]
    b=read('mid')[j]
    c=a['c']
    assert c==b['c'] and sum(c)==0 and len(c)==int(j) and b['cuts']==[300]*3+[244]*2
    s=a['signed']
    E,Eu=map(q,s['E'])
    signed=Eu-sum(q(s[k][0]) for k in ('G','3','5'))
    assert signed==q(a['S7'])
    L=q(a['C3']['upper'])+q(a['C5']['upper'])+signed/2
    assert L==q(a['L'])
    assert sum(map(q,b['mid'].values()))+q(b['omitted'])<=q(b['total'])
    rest=q(b['far'])+q(b['total'])
    target=F(t,100)
    bound=2*(E/target-L)-rest
    tick=F(1,10**8)
    band=bound//tick*tick
    if '--red' in sys.argv:band+=tick
    diff=E-target*(L+(rest+band)/2)
    print(j,band,diff,flush=True)
    assert 0<diff<=target*tick/2,'one extra unit exhausts the certificate'
    doc[j]={k:rat(globals()[k]) for k in ('E','signed','L','rest','target','band','diff')}
f=base.with_suffix('.json')
if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(f.read_text())==doc
