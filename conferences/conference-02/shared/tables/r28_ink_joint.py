"""Replaces r27_ink7 combined ratio. --red tests the archived scalar gate only."""
import sys,json,runpy
from fractions import Fraction as F
from pathlib import Path
base=Path(__file__).resolve()
root=base.parent
if not (root/'r28_rough7_rough9_g3_v2_verify.py').exists(): root=root/'../../shared/tables'
out=base.with_suffix('.json')
assert __debug__
def gate(d):
    m={k:F(v['num'],v['den']) for k,v in d.items()}
    assert m['cp5']+m['cp7']>0 and m['q3']<0
    ratio=(m['g0']+m['e3']+m['e5']+m['e7'])/(m['cp5']+m['cp7'])
    print('floor millionths',ratio*10**6//1)
    assert ratio==m['ratio'] and ratio>(1300 if '--red' in sys.argv else 1230)
if '--red' in sys.argv or '--scalar' in sys.argv:
    gate(json.loads(out.read_text()))
    sys.exit()
write='--write' in sys.argv
sys.argv=sys.argv[:1]
layer=runpy.run_path(str(root/'r28_ink_layer.py'))
v=runpy.run_path(str(root/'r28_rough7_rough9_g3_v2_verify.py'))
c=[2,-1,-1]
g=v['g_iv'](F(0),F(0),c)
integrate=v['integrate_u_exact']
_,_,q3,e3,p3,_=integrate(3,F(9),c,g,F(1,30000),F(0),F(1,256),F(1,256),target_neg=True,clip_bug_red=False)
assert p3==0 and q3<0
_,_,_,e5,p5,_=integrate(5,F(9),c,g,F(1,5000),F(1,5000000),F(1,64),F(1,128),target_neg=False,clip_bug_red=False)
e7,p7=layer['e'],layer['cp']
ratio=(g[0]+e3+e5+e7)/(p5+p7)
d={k:dict(num=x.numerator,den=x.denominator) for k,x in dict(g0=g[0],q3=q3,e3=e3,e5=e5,e7=e7,cp5=p5,cp7=p7,ratio=ratio).items()}
gate(d)
if write: out.write_text(json.dumps(d,indent=2)+'\n')
assert json.loads(out.read_text())==d
