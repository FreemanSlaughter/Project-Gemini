"""Cell 10. Exchangeable local laws with separate prices for three deficits."""
from fractions import Fraction as Q
from math import comb as C
from pathlib import Path
import json,sys
assert __debug__
def rat(q):
    return dict(num=q.numerator,den=q.denominator)
def moments(n,k):
    return [Q(C(k,r),C(n,r)) for r in [1,2,3]]
def row(m,b):
    x,y,z=m
    assert 0<=b<=1 and b>=x
    # Every specific pattern on a low triple and a pair with 6.
    assert min(z,y-z,x-2*y+z,1-3*x+3*y-z,x,b-x,1-b)>=0
    A,B,D=5*x,10*y,10*z
    P=1+2*A+4*B-8*D-2*b
    H=A-2*B+3*D
    G=2*A-3*B+3*D
    h=3*x-3*y+z
    assert h==1 and P==9-2*H-G+2*(h-b)
    return list(map(rat,[x,y,z,b,P,-H,-G,h-b]))
def main():
    # Compare coefficients of 1,A,B,D,b,s.
    for i in range(6):
        c,A,B,D,b,s=[Q(i==j) for j in range(6)]
        H=A-2*B+3*D
        G=2*A-3*B+3*D
        h=(6*A-3*B+D)/10
        assert c+2*A+4*B-8*D-2*b-4*s==9*c-2*H-G-8*(c-h)+2*(h-b-s)-2*s
    mix=[(9*x+2*y)/11 for x,y in zip(moments(3,2),moments(3,3))]
    rows=[row(moments(5,3),Q(1)),row(moments(4,2),Q(1)),row(mix,Q(1)),row(moments(5,3),Q(3,5))]
    assert [a[4] for a in rows]==list(map(rat,[Q(9),Q(32,3),Q(109,11),Q(49,5)]))
    assert [a[5:] for a in rows]==[list(map(rat,v)) for v in [(0,0,0),(Q(5,6),0,0),(0,Q(10,11),0),(0,0,Q(2,5))]]
    doc=dict(fields=['single','pair','triple','six','price','minus_H','minus_G','h-b-s'],rows=rows)
    p=Path(__file__).with_suffix('.json')
    if '--make' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
    assert json.loads(p.read_text())==doc
    if '--red' in sys.argv:assert all(a[4]['num']<=9*a[4]['den'] for a in rows if a[5]['num']==a[7]['num']==0),'dropping G permits 109/11'
    print('PASS 6 coefficients and 4 local laws')
if __name__=='__main__':main()
