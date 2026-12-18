"""Shift two on lengths 2,3,4 only. Run following the component replays."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
assert __debug__
base=Path(__file__).resolve()
def read(k):return json.loads(base.with_name('r29_'+k+'.json').read_text())
def q(d):return F(d['num'],d['den'])
def rat(v):return dict(num=v.numerator,den=v.denominator)
u=10**8
four=read('four_lengths')
low=read('three_more')
tail=read('three_split')
fifth=read('three_fifth')
assert low['N']==tail['N']==244 and (tail['M'],tail['U'],tail['K'])==(24,3000,71)
assert sum(map(q,low['prices'].values()))==q(low['low'])
assert set(map(int,low['prices']))=={9,11,13,15}
assert set(map(int,tail['prices']))==set(range(7,72,2))
assert sum(map(q,tail['prices'].values()))+q(tail['omitted'])<=q(tail['mid'])
assert fifth['c']==[1,-1,0,0]
d={int(k):list(map(q,v)) for k,v in four['signed_lengths'].items()}
lo,hi=[sum(d[k][j] for k in (2,3,4)) for j in (0,1)]
C5=F(-((-q(fifth['upper'])*u)//1),u)
B=q(four['band']['7'])+q(low['low'])+q(tail['mid'])+q(tail['far'])
S=F(-((-q(four['seven_up_signed'])*u)//1),u)
E=F(2221439,1000000)
assert F(314159,100000)**2>2*E**2
six=4*d[6][1]
assert six==q(four['six_cost'])
even=F(1,100000)
ceiling=E-4*C5-six-2*(B+S)-even
print('1e-8 units',[(k,globals()[k]*u//1) for k in ('lo','hi','C5','six','B','S','ceiling')])
assert F(1211253,10**6)<lo<=hi<F(1211254,10**6)
assert (C5,six,B,S)==tuple(F(x,u) for x in (284900,19309576,34620342,5340517))
assert ceiling==F(121772006,u)
T=F(1215,1000)
margin=ceiling-T
assert T>hi and margin>F(27,10**4)
if '--red' in sys.argv:assert ceiling>F(1218,1000),'1.218 exhausts the margin'
if '--red-fifth' in sys.argv:assert ceiling+4*C5-4*F(5,1000)>lo,'a 0.005 fifth bound fails the reference test'
doc={k:rat(globals()[k]) for k in 'lo hi C5 six B S E even ceiling T margin'.split()}
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',margin)
