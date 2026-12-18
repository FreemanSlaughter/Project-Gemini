"""Exact arithmetic for fixed-fraction omissions in r28_fraction.md."""
from fractions import Fraction as Q
from pathlib import Path
from math import ceil
import json,sys
if not __debug__: raise RuntimeError("assertions required")
def rat(x):return dict(num=x.numerator,den=x.denominator)
rows=[]
for r in (2,4,8,64):
    delta=Q(1,r)
    for z in (1,3,17,1024,10**6):
        tau=Q(1,z)
        C=max(16*r,(2*z).bit_length())
        D=ceil(64*C/delta)
        A=D if '--red' in sys.argv else ceil(16*D/delta)
        M=A*(2**C)
        assert A+D <= tau*M
        assert Q(2*D,A*C)<=delta/(8*C),'collision allowance exceeded'
        assert D*delta/(16*C)>=4
        assert 1+Q(D)*delta/(16*C)>2
        gap=delta/(8*C)
        assert Q(5,4)*delta/(2*C)-gap==4*gap
        assert 2*delta/(8*C)+gap==3*gap
        rows.append(dict(delta=rat(delta),tau=rat(tau),C=C,D=D,A=A,M=M,gap=rat(gap)))
# Test equal-label extraction using shifted prefixes.
checks=0
for h in range(1,80):
    for z in (1,3,17,1024):
        tau=Q(1,z)
        n=h+int(tau*h/2)
        weights=[Q(1,i) for i in range(n-h+1,n+1)]
        assert n-h<=tau*n
        eff=sum(weights)**2/sum(w*w for w in weights)
        assert eff>=tau*tau*h/16
        checks+=1
# First N harmonic weights, no omissions: dyadic block sum <= 1 per block.
p=16
if '--red-head' in sys.argv:assert (1+p)**2>=2**p//16,'untrimmed effective size too small'
doc=dict(scope='parameter checks, shifted prefix lower bounds and untrimmed obstruction',
         choices=rows,checks=checks,untrimmed_N=2**p,untrimmed_eff_upper=(1+p)**2)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',len(rows),checks)
