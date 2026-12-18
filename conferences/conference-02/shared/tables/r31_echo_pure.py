"""Check the homogeneous-slot count patterns and the strict repacking example."""
import json, sys
from itertools import combinations_with_replacement as cwr
from fractions import Fraction as Q
from pathlib import Path
assert __debug__
def q(x):
    x=Q(x)
    return dict(num=x.numerator,den=x.denominator)
def test():
    kept=[]
    count=0
    for r in range(1,7):
        for ks in cwr(range(1,7),r):
            count+=1
            charge=sum(Q(1,k) for k in ks)
            if sum(Q(1,k+1) for k in ks)>=1: continue
            if charge-Q(1,ks[-1])>=1: continue
            if '--red' in sys.argv:
                assert charge<=Q(7,6),('exception',ks,charge)
            assert charge<=Q(7,6) or ks==(3,4,5,5,5)
            kept.append(dict(pattern=ks,charge=q(charge)))
    assert count==923
    assert 4*5<21 and 2*5<3*4 and 21+4-1==24
    assert 6*4==8*3 and 3*5<2*8
    # An actual feasible slot witnessing why the exceptional pattern matters.
    y,x,z=Q(5,18),Q(21,100),Q(1,6)
    assert y+x+3*z<1
    for w,k in [(y,3),(x,4),(z,5)]:
        assert k*w<1<=k*w+z
    assert 3*x+2*z<1 and 2*x<3*z
    old=6*x+3*z
    new=8*x
    if '--red-price' in sys.argv:
        assert old<=new,('old optimum fails',old,new)
    assert 60*6+23<10*39
    if '--red-multiplicity' in sys.argv:
        assert 5*4<20,'twenty occurrences can all come from five four-blocks'
    return dict(checked=count,kept=kept,old=q(old),new=q(new),slot=[q(t) for t in [y,x,z,z,z]],
                ratio=q(Q(7,6)),additive=q(Q(38,6)))
if __name__=='__main__':
    data=test()
    path=Path(__file__).with_suffix('.json')
    raw=json.dumps(data,sort_keys=True,indent=2)+'\n'
    if '--write' in sys.argv:path.write_text(raw)
    assert path.read_text()==raw
    print('PASS',data['checked'],len(data['kept']),data['old'],data['new'])
