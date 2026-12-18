"""Four-of-five sign laws. Pure Fraction verification of the sharp deficit slope."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
import json,sys
assert __debug__
def q(v):return dict(num=v.numerator,den=v.denominator)
domains=list(combinations(range(5),4))
hits=[(0,1,2),(0,3,4),(1,2,3)]
for domain in domains:
    T=next(set(t) for t in hits if set(t)<=set(domain))
    for k in range(5):
        assert 1+5*k-5*comb(k,3)-2*(k>=2)<=9
        for subset in combinations(domain,k):
            if k>=2:assert T.intersection(subset)
rows=[]
for n in range(5):
    for b in (0,1):
        A,B,D=[F(comb(5,k)*comb(n,k),comb(4,k)) for k in (1,2,3)]
        # Weight n among the four, sixth negative iff b.
        P=1+2*A+4*B-8*D-2*b-4*A*(1-b)
        H=A-2*B+3*D
        assert P+2*H==1-5*comb(n,3)+(5*n-2)*b<=9
        rows.append(dict(L=n,six=b,P=q(P),H=q(H)))
        if b and n in (2,3):
            # Uniform n-subsets on each four-set and always a negative sixth.
            seen={}
            for domain in domains:
                samples=list(combinations(domain,n))
                for k in range(4):
                    for S in combinations(domain,k):
                        x=F(sum(set(S)<=set(T) for T in samples),len(samples))
                        assert seen.setdefault(S,x)==x
            assert [sum(x for S,x in seen.items() if len(S)==k)for k in (1,2,3)]==[A,B,D]
            if n==2:
                assert (P,H)==(F(32,3),F(-5,6))
                if '--red' in sys.argv:assert P<=9,'uniform pair without the inequality'
                if '--red-slope' in sys.argv:assert P+F(199,100)*H<=9,'slope below two'
            else:
                assert (P,H)==(F(13,2),F(5,4)) and A+2*B-A*A==F(-5,16)
# Equality at H=0 via a genuine uniform triple on five, sixth negative.
assert 1+2*3+4*3-8-2==9 and 3-2*3+3==0
doc=dict(scope='Cell 10 with five four-subsets each joined to 6. Local upper price P+2H<=9.',rows=rows,hit_triples_one_based=[[i+1 for i in t] for t in hits])
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(path.read_text())
print('PASS 10 rows, uniform pair and triple witnesses, sharp slope 2')
