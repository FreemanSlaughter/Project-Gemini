"""Tightening of r28_discrete using a separate band threshold and triangle."""
from fractions import Fraction as F
from pathlib import Path
import runpy,json,sys
assert __debug__
base=Path(__file__).resolve()
saved=sys.argv
sys.argv=saved[:1]
v=runpy.run_path(str(base.with_name('r28_discrete.py')))
sys.argv=saved
read,q,rat=(v[key] for key in ('read','q','rat'))
a,b=read('more'),read('split')
assert a['freq']==b['N']==244 and b['N7']==read('band')['freq']==180
assert b['U']==3000 and b['K']==71
assert set(map(int,a['charges']))=={9,11,13,15}
assert set(map(int,b['prices']))==set(range(7,72,2))
u=10**8
assert sum(map(q,a['charges'].values()))==q(a['total'])==F(218901225,u)
assert sum(map(q,b['prices'].values()))+q(b['omitted'])==q(b['total'])<F(145853747,u)
assert q(read('band')['charges']['7'])==F(350748986,u)
B=F(350748986+218901225+145853747+35389779,u)
C3=F(687074156,u)
assert q(read('triangle')['upper'])<C3
C=C3+v['c5']+(B+v['S'])/2
ratio=v['e']/C
assert ratio==F(5553603600,2608131049)>F(21293422,10**7)
if '--red' in sys.argv:assert ratio>F(212935,10**5),'2.12935 misses'
floor=(v['e']-2*C)/(17*(v['r']+F(1,10**12)))
print(B,C,ratio,floor,floor*10**7//1)
doc=dict(c=[19,-21,4,-2],absolute_tail=rat(B),positive_charge=rat(C),numerator=rat(v['e']),ratio=rat(ratio),prime_floor_at_two=rat(floor))
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(path.read_text())
