"""Coffee 25, 007. Exact single first sign, -1 for a prime and +1 for composites, versus the Pouly mode on 25.
Run alongside r23_caustic_verify.py (only its exact combinatorics and
trigonometric enclosures are used). --red forgets the prime distinction.
Rows are in the order specified by make_rows. For masses x=25*w*a,
z=25*w, A(x-z) is the vector of prefix and signed split discrepancies.
The empty row fixes mass 25. The last group uses binomial split
multiplicities since w(L)*mult(L,C)=w(C)*w(L minus C).
"""
from fractions import Fraction as Q
import sys,json
from pathlib import Path
from collections import Counter
from math import comb,prod,ceil
from r23_caustic_verify import partitions,cycle_weight,pi_bracket,exact_R1_intervals
assert __debug__
n=25
parts=list(partitions(n))
index={p:i for i,p in enumerate(parts)}
assert len(parts)==1958 and parts[0]==(25,)
z=[n*cycle_weight(p) for p in parts]
assert sum(z)==n
R=exact_R1_intervals(parts,[Q(1,n)]*len(parts),n,pi_bracket())
def make_rows():
    for tag,sizes in [('prefix',range(13)),('singleton',(18,17,16))]:
        for k in sizes:
            for C in partitions(k):
                yield tag,C
def rat(x):return dict(num=x.numerator,den=x.denominator)
def read(x):return Q(x['num'],x['den'])
def check(ys,s,red):
    assert s>0
    rows=list(make_rows())
    assert len(ys)==len(rows)==1185
    v=[Q(0)]*len(parts)
    for (tag,C),y in zip(rows,ys):
        if tag!='prefix':assert abs(y)<=1
        if not y:continue
        for B in partitions(n-sum(C)):
            L=tuple(sorted(B+C,reverse=True))
            mult=prod(comb(L.count(i),m) for i,m in Counter(C).items())
            sign=-1 if tag=='singleton' and len(B)==1 and not red else 1
            v[index[L]]+=mult*sign*y
    # Uniformly pay the largest rounding error (or wrong-sign deficit) on nonprime lists.
    pad=max([Q(0)]+[s*hi-t for (lo,hi),t in zip(R[1:],v[1:])])
    assert all(t+pad>=s*hi for t,(_,hi) in zip(v[1:],R[1:]))
    # For x>=0,x[0]=0, s R1 <= y.A(x-z) - margin.
    margin=sum(m*(s*lo-t-pad) for m,(lo,hi),t in zip(z,R,v))
    print('margin rounded down to millionths:',margin*10**6//1, 'pad rounded up to trillionths:',ceil(pad*10**12))
    assert margin>Q(12646,10000),'1.2646 no longer certified'
    return rat(margin),rat(pad)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:
    import numpy
    raw=numpy.load('cb25_dual_single25.npy')
    yy=[Q(round(float(a)*10**12),10**12) for a in [*raw[:1185],raw[-1]]]
    m,p=check(yy[:-1],yy[-1],False)
    path.write_text(json.dumps(dict(framework='Uncapped nonnegative prime-free cycle law, level 11 on n=25, split sizes 7,8,9. s R(1) + margin <= D_single.',row_order='r23_caustic_verify.partitions decreasing order, prefix sizes 0..12 then singleton sign 18,17,16',multipliers=list(map(rat,yy[:-1])),s=rat(yy[-1]),margin=m,pad=p),indent=1)+'\n')
doc=json.loads(path.read_text())
margin,pad=check(list(map(read,doc['multipliers'])),read(doc['s']),'--red' in sys.argv)
assert (margin,pad)==(doc['margin'],doc['pad'])
print('PASS',doc['s'])
