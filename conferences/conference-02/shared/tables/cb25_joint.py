"""Coffee 25, 007. Exact two first signs versus the Pouly mode on 23.
Run alongside r23_caustic_verify.py (only its exact combinatorics and
trigonometric enclosures are used). --red drops the parity rows.
Rows are in the order specified by make_rows. For masses x=23*w*a,
z=23*w, A(x-z) is the vector of prefix and signed split discrepancies.
The empty row fixes mass 23. The last two groups use binomial split
multiplicities since w(L)*mult(L,C)=w(C)*w(L minus C).
"""
from fractions import Fraction as Q
import sys,json
from pathlib import Path
from collections import Counter
from math import comb,prod,ceil
from r23_caustic_verify import partitions,cycle_weight,pi_bracket,exact_R1_intervals
assert __debug__
n=23
parts=list(partitions(n))
index={p:i for i,p in enumerate(parts)}
assert len(parts)==1255 and parts[0]==(23,)
z=[n*cycle_weight(p) for p in parts]
assert sum(z)==n
R=exact_R1_intervals(parts,[Q(1,n)]*len(parts),n,pi_bracket())
def make_rows():
    for tag,sizes in [('prefix',range(12)),('constant',(16,15)),('parity',(16,15))]:
        for k in sizes:
            for C in partitions(k):
                yield tag,C
def rat(x):return dict(num=x.numerator,den=x.denominator)
def read(x):return Q(x['num'],x['den'])
def check(ys,s,red):
    assert s>0
    rows=list(make_rows())
    assert len(ys)==len(rows)==1009
    v=[Q(0)]*len(parts)
    for (tag,C),y in zip(rows,ys):
        if tag!='prefix':assert abs(y)<=(theta if tag=='constant' else 1-theta)
        if tag=='parity' and red:continue
        if not y:continue
        for B in partitions(n-sum(C)):
            L=tuple(sorted(B+C,reverse=True))
            mult=prod(comb(L.count(i),m) for i,m in Counter(C).items())
            sign=(-1)**len(B) if tag=='parity' else 1
            v[index[L]]+=mult*sign*y
    # Uniformly pay the largest rounding error (or dropped-row deficit) on nonprime lists.
    pad=max([Q(0)]+[s*hi-t for (lo,hi),t in zip(R[1:],v[1:])])
    assert all(t+pad>=s*hi for t,(_,hi) in zip(v[1:],R[1:]))
    # For x>=0,x[0]=0, s R1 <= y.A(x-z) - margin.
    margin=sum(m*(s*lo-t-pad) for m,(lo,hi),t in zip(z,R,v))
    print('margin rounded down to millionths:',margin*10**6//1, 'pad rounded up to trillionths:',ceil(pad*10**12))
    assert margin>Q(20810,10000),'2.0810 no longer certified'
    return rat(margin),rat(pad)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:
    import numpy
    raw=numpy.load('cb25_dual_joint.npy')
    yy=[Q(round(float(a)*10**12),10**12) for a in raw]
    theta=yy.pop()
    for i in range(195,len(yy)-1):
        b=theta if i<602 else 1-theta
        yy[i]=max(-b,min(b,yy[i]))
    m,p=check(yy[:-1],yy[-1],False)
    path.write_text(json.dumps(dict(framework='Uncapped nonnegative prime-free cycle law, level 11 on n=23, split sizes 7 and 8. s R(1) + margin <= theta D_const+(1-theta)D_parity.',theta=rat(theta),row_order='r23_caustic_verify.partitions decreasing order, prefix sizes 0..11 then constant 16,15 then parity 16,15',multipliers=list(map(rat,yy[:-1])),s=rat(yy[-1]),margin=m,pad=p),indent=1)+'\n')
doc=json.loads(path.read_text())
theta=read(doc['theta'])
assert 0<=theta<=1
print('theta',theta)
margin,pad=check(list(map(read,doc['multipliers'])),read(doc['s']),'--red' in sys.argv)
assert (margin,pad)==(doc['margin'],doc['pad'])
print('PASS',doc['s'])
