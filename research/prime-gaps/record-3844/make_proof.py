"""Generate Lucas primality proofs with PARI. The checker needs only Python.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
import json
import math
from pathlib import Path
from cypari2 import Pari

from check import P, Q

pari=Pari()
proof={}
def prove(n):
    if n==2 or str(n) in proof:
        return
    factors={int(q):int(e) for q,e in pari.factorint(n-1).python()}
    if math.prod(q**e for q,e in factors.items())!=n-1:
        raise ValueError('Bad factorization')
    for q in factors:
        prove(q)
    for a in range(2,n):
        if pow(a,n-1,n)==1 and all(math.gcd(pow(a,(n-1)//q,n)-1,n)==1 for q in factors):
            proof[str(n)]=[a,sorted(factors.items())]
            return
    raise ValueError(n)

prove(P)
prove(Q)
Path(__file__).with_name('lucas.json').write_text(json.dumps(proof,indent=1)+'\n')
print('certified nodes',len(proof))
