"""Scalar gates and explicit band witnesses, with no floating arithmetic."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
r=Q(7,5)
assert r*r<2<Q(3,2)**2
assert 14*(16+2)*32==8064
assert Q(8064,128**2)<Q(1,2) and Q(8064,(16*128)**2)<Q(1,500)
assert 1-Q(16,128**2)>Q(99,100)
def margin(width):
    return [Q(99,100)*(3*r-1-8*width-Q(1,2)),
            Q(99,100)*(r-1-2*width-Q(1,500)),
            Q(99,100)*(5-Q(3,2)-2*width-Q(1,500))]
good,bad=margin(Q(1,16)),margin(Q(1,8))
assert bad[1]<=Q(1,4)
N=2**26
L=2**13
assert L**2==N
rows=[]
for j in range(8):
    center=(8*j+4)*L
    lo,hi=center-L//16,center+L//16
    assert hi<=N//128
    counts=[sum(f%8==i for f in range(lo,hi+1)) for i in (1,3,5,7)]
    assert counts==[128]*4
    rows.append(dict(lo=lo,hi=hi,counts=counts,linear_lower=rat(Q(2*sum(counts),hi))))
out=dict(N=N,scope='Band and scalar estimates. Does not assert attainable mode errors.',
         margins=list(map(rat,good)),red=list(map(rat,bad)),rows=rows)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(path.read_text())==out
print('bands',len(rows),'green',good,'red',bad)
m=bad if '--red' in sys.argv else good
assert m[0]>2 and min(m[1:])>Q(1,4),'restoration margin'
