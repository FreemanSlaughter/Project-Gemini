"""Discrete four-mode upgrade. Run next to r29_screen and r28_tight replays."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
assert __debug__
path=Path(__file__).resolve()
def table(name):
    f=path.with_name(name+'.json')
    if not f.exists():f=path.parents[3]/'shared'/'tables'/f.name
    return json.loads(f.read_text())
def q(x):return F(x['num'],x['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def up(v):return F(-((-v*10**8)//1),10**8)
def far_bound(c):
    assert sum(c)==0 and 0<len(c)<=6000
    moments=[sum(a*(2*j+1)**k for j,a in enumerate(c)) for k in (2,4)]
    size=sum(abs(a)*(2*j+1)**6 for j,a in enumerate(c))
    D=16*3000**2
    bound=max(abs(moments[0]),abs(moments[0]+F(moments[1],D)))+F(size,D*(D-(2*len(c)-1)**2))
    x=table('r29_screen')
    assert x['U']==3000 and q(x['far'])==F(199987,20000000)
    return bound,up(q(x['far'])*bound*125/1001)
if __name__=='__main__':
    t=table('r28_tight')
    c=t['c']
    assert c==[19,-21,4,-2]
    moment,far=far_bound(c)
    before=q(t['absolute_tail'])
    e=q(t['numerator'])
    assert before==F(750893737,10**8) and e==F(27768018,10**6)
    B=before-F(35389779,10**8)+far
    C=q(t['positive_charge'])+(B-before)/2
    assert C==F(687074156+207815600,10**8)+(B+F(674578,10**6))/2
    ratio=e/C
    root=F(1414213562374,10**12)
    assert root**2>2
    floor=(e-2*C)/(17*root)
    print('1e-8 units',*(v*10**8//1 for v in (far,B,C,ratio,floor)))
    assert far<F(211,1000) and ratio>F(214,100)
    if '--red' in sys.argv:assert ratio>F(2142,1000),'2.142 misses'
    doc=dict(c=c,U=3000,**{k:rat(globals()[k]) for k in ('moment','far','B','C','ratio','floor')})
    f=path.with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
    assert json.loads(f.read_text())==doc
