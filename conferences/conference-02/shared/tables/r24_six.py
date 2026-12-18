"""Replay the two six-object exponent laws. Execute beside r24_six.json."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
from sys import argv

A=[(9,)]*2+[(2,2,2,3)]+[(2,7)]*2+[(2,3,4)]
B=[(2,2,5)]*3+[(3,6)]*2+[(4,5)]
def census(rows):
    visible,sign=Counter(),Counter()
    odd=prime=marked=0
    for row in rows:
        assert sum(row)==9 and all(x*5>9 for x in row)
        k=len(row)
        odd+=k%2
        prime+=k==1
        for i in range(k+1):
            for parts in combinations(row,i):
                if 2*sum(parts)<9:
                    visible[parts]+=1
                    sign[parts]+=(-1)**(k-i)
                    marked+=int(i>0)*(k%2)
    assert marked==3*(odd-prime)
    return dict(rows=rows, odd=odd, prime=prime, odd_visible_nonempty=marked,
                census=[dict(parts=q, count=visible[q], signed_cofactor=sign[q])
                        for q in sorted(visible)])
a,b=census(A),census(B)
def counts(a):
    return {e['parts']:e['count'] for e in a['census']}
assert counts(a)==counts(b)=={():6,(2,):6,(3,):2,(4,):1,(2,2):3}
assert a['odd']==b['odd']==3 and [a['prime'],b['prime']]==[2,0]
assert [next(e['signed_cofactor'] for e in m['census'] if e['parts']==(2,)) for m in [a,b]]==[-4,6]
c=census(B[:-1]+[(3,6)])
assert c['odd']==b['odd'] and counts(c)!=counts(a)
r=dict(denominator=9, divisor_cutoff='1/5', visibility='sum < 9/2, subsets of labelled positions',
       A=a,B=b, red_control_replace_last_B_row=c,
       signed_control='prefix (2,) weighted by (-1)^cofactor_length separates A and B',
       rationals={k:dict(num=x.numerator,den=x.denominator) for k,x in
                  [('prime_gap',Fraction(2,6)),('odd_mass',Fraction(3,6))]})
path=Path(__file__).with_suffix('.json')
data=json.dumps(r,indent=2)+'\n'
if '--generate' in argv: path.write_text(data)
assert json.loads(path.read_text())==json.loads(data)
print('Verified',counts(a),'odd totals 3,3. Prime totals 2,0. Signed prefix (2,) -4,6. Red control rejected.')
