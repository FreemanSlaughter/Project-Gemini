"""Finite witness and count checks for r28_private.md."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import json,sys
if not __debug__: raise RuntimeError("assertions required")
def rat(x): return dict(num=x.numerator,den=x.denominator)
p=Q(3,5)
q=Q(1,10) if '--red' in sys.argv else Q(4,25) if '--red-count' in sys.argv else Q(7,50)
lo,hi=Q(17,100),Q(19,100)
assert 3*lo>Q(1,2) and 2*hi<Q(1,2) and 6*lo>1 and 5*hi<1
assert 0<q<p<1
cov=[p-q,p+q-2*p*p]
assert min(cov)>=0, "two-singleton covariance fails"
atom=1-2*p+q
assert atom<0, "ordinary pair sign law possible"
scores=[1-2*m*p+4*comb(m,2)*q for m in range(6)]
assert max(map(abs,scores))<=1, "projection outside [0,2]"
# For deterministic R successes, the conditional variance inequality is tight.
rows=0
for L in range(2,25):
    for R in range(1,L+1):
        w=[Q(comb(R,k),comb(L,k)) for k in range(L+1)]
        for k in range(min(L-1,R)):
            h=L-k
            a,b,c=w[k:k+3]
            assert a*(b+(h-1)*c)==h*b*b
            assert (h-1)*c/b==h*b/a-1
            rows+=1
doc=dict(scope="strict separation and deterministic-count equalities",lo=rat(lo),hi=rat(hi),
    p=rat(p),q=rat(q),covariance_eigenvalues=list(map(rat,cov)),both_positive=rat(atom),
    projection_sums=list(map(rat,scores)),count_equalities=rows)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv: path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',scores,cov,atom,rows)
