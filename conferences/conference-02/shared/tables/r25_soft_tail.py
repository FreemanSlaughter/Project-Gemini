"""Scalar checks for the ordered-cube soft-mark tail in Paper 04.
--red asks the same estimate to start one length earlier.
"""
from fractions import Fraction as F
from math import comb, perm
from pathlib import Path
import sys,json
assert __debug__
def rat(q): return dict(num=q.numerator,den=q.denominator)
def norm(j):
    r=j-1
    return 2**r*max(F(24,19)*perm(8,r)+F(3,133)*perm(160,r),F(2,7)*perm(48,r))
norms=[F(1,2),F(1)]+[norm(j) for j in range(2,5)]
D=sum(comb(4,j)*2**(4-j)*v for j,v in enumerate(norms))
K=33 if '--red' in sys.argv else 34
total=F(723789,5000000)
block=F(144059,10**6)
tail=D/2**(K-4)
assert block+tail<total,('insufficient tail budget',K,tail,total-block)
out=dict(derivative_bounds=list(map(rat,norms)),D=rat(D),first_tail_length=K,
         tail=rat(tail),sufficient_block_5_through_33=rat(block),slack=rat(total-block-tail),
         scope='Scalar tail constant. The middle block is a target, not a computed bound.',
         red='starting at 33 exceeds the same tail budget')
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
assert out==json.loads(p.read_text())
print(out)
