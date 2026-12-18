"""Finite local factor identities in the candidate mean square."""
from fractions import Fraction as F
import sys,json
from pathlib import Path
assert __debug__
data=json.loads(Path(__file__).with_suffix('.json').read_text())
r=data['rankin']
assert F(r['num'],r['den'])==F(1,2)
tests=0
for p in data["primes"]:
    assert p>=3 and all(p%i for i in range(2,p))
    c=F(p*(p-2),(p-1)**2)
    for a in range(p):
        for b in range(p):
            survive=sum((a*n+2)%p!=0 and (b*n+2)%p!=0 for n in range(p))
            local=F(p*survive,(p-1)**2)
            h=(2 if not a and not b else int(a*b*(a-b)%p==0))
            if '--red' in sys.argv:h=min(h,1)
            if '--red-collision' in sys.argv and a==b and a:h=0
            assert local==c*(1+F(h,p-2)),('mismatch',p,a,b,local,h)
            tests+=1
print('residue pairs',tests)
