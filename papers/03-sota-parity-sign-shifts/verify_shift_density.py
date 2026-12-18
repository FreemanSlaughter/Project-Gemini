"""Residue-extension arithmetic. The input is the six-shift hitting property."""
from fractions import Fraction as Q
from itertools import combinations
import json,sys
from pathlib import Path
# Work in units where X + 2Y < 5/2. X is the within-row mass.
# A row lists (a, b, m): extend into m allowed cells facing a own-row
# and b other-row shifts. We need aX+bY < m.
cases=[
 ('one', Q(0), Q(4,5), [(5,0,4)]),
 ('split', Q(4,5), Q(1), [(4,0,5),(0,1,1)]),
 ('four_two', Q(1), Q(5,3), [(3,0,5),(1,4,4)]),
 ('three_three', Q(5,3), Q(5,2), [(2,0,5),(1,3,3),(2,3,5)])]
def rat(x):
    x=Q(x)
    return dict(num=str(x.numerator),den=str(x.denominator))
def run():
    rows=[]
    for name,l,r,tests in cases:
        for a,b,m in tests:
            cap=max(a*x+b*(Q(5,2)-x)/2 for x in (l,r))
            assert cap<=m and (b or cap<m or a*r==m)
            rows.append(dict(case=name,lo=rat(l),hi=rat(r),a=a,b=b,cells=m,cap=rat(cap)))
    # Split: X<1 permits four distinct columns. Cover Y + (X-1/5)/4.
    bound=max((Q(5,2)-x)/2+(x-Q(1,5))/4 for x in (Q(4,5),Q(1)))
    assert bound==1 and Q(1,5)*5==1
    for missing in range(5):
        for r in range(1,5):
            assert any(j!=missing and (j+r)%5!=missing for j in range(5))
    # The endpoint cannot be increased for abstract hitting sets.
    # Any admissible six occupy at most four classes mod 12 by mod 2 and 3.
    red=Q(1,11)
    assert max(sum(i%2!=a and i%3!=b for i in range(12))
               for a in range(2) for b in range(3))==4<6
    assert Q(5,2)/30==Q(1,12)<red
    return dict(tier='Exact rational',framework='Any positive-difference set meeting every admissible six-tuple',
        conclusion='Lower Banach density among all positive integers, also after inverse dilation by any positive integer',
        density=rat(Q(1,12)),budget=rat(Q(5,2)),split_cap=rat(bound),rows=rows,
        red=dict(proposed=rat(red),witness='positive multiples of 12',density=rat(Q(1,12)),max_residues=4))
if __name__=='__main__':
    data=run()
    if len(sys.argv)==2:Path(sys.argv[1]).write_text(json.dumps(data,indent=2)+'\n')
    else:print(json.dumps(data))
