"""Strict-capacity two-mass recovery. Run next to the JSON with no dependencies."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json,sys
assert __debug__
def split(num):
    return dict(num=num.numerator,den=num.denominator)

def generate():
    cases=[]
    for k in range(2,7):
        for j in range(1,k):
            for q in range(j,k+1):
                # a <= q_a <= k, |a*q-j*q_a|<j. Once q_a>a no later q_b=b.
                choices=[[s for s in range(a,k+1) if abs(a*q-j*s)<j] for a in range(1,j)]
                for sub in product(*choices):
                    row=(0,)+sub+(q,)
                    if any(row[a]>a and row[a+1]==a+1 for a in range(j)):continue
                    delta=[Q(a*q,j)-v for a,v in enumerate(row)]
                    D=max(delta)
                    if D>Q(2*k,15):
                        assert 3<=k<=5 and j==k-1 and q==k and row[:-1]==tuple(range(j))
                        assert D<=Q(k,6) and Q(1,k*j)>=Q(1,20)
                    cases.append(dict(k=k,j=j,q=row,maximum=split(D)))
    assert 2*7*6-15*5==9
    # 2k(k-1)-15(k-2) = 2(k-7)^2 + 11(k-7) + 9.
    assert Q(35,34)*Q(17,15)==Q(7,6)
    assert Q(35,34)*Q(4,3)<Q(3,2)
    for r in range(6):
        base=1 if r==1 else 0
        assert (2*(6*base+r)+14)//15 <= base+(r+4)//6
    # Strict capacity 22. The two best costs at each heavy slot count.
    examples=[]
    for t in (1,2):
        g=2
        heavy=2//t
        light=(21-9*heavy)//4
        pure=(max(0,6-light*t)+4)//5
        examples.append(dict(heavy_slots=t,light_per_heavy=light,d=t+pure,cost=t*9+pure*4))
    assert examples[0]['cost']==17 and examples[1]['cost']==18
    cap=3 if '--red' in sys.argv else 4
    assert 6*examples[0]['d']<=7*g+cap,('6d-7g',6*examples[0]['d']-7*g,'claimed cap',cap)
    # Strict capacity 12, fees 5 and 2 in doubled cost units.
    rows=[]
    for a,b in product(range(3),range(4)):
        if not 0<5*a+3*b<12:continue
        gap=2*(5 if a else 3)-5*a-2*b
        assert gap>=0 and (gap==0)==((a,b) in [(2,0),(0,3)])
        rows.append([a,b,gap])
    assert 3*2==6 and 4*3==2*6 and 5+2*3<12
    rate=Q(29,25) if '--red-rate' in sys.argv else Q(7,6)
    assert 3+4<=6*rate,('required slots',7,'proposed rate',rate)
    return dict(rate=split(rate),additive=split(Q(cap,6)),mixed=split(Q(1,34)),small_profiles=cases,cap22=examples,cap12=rows)
if __name__=='__main__':
    data=generate()
    assert json.loads(json.dumps(data))==json.loads(Path(__file__).with_suffix('.json').read_text())
    print(len(data['small_profiles']),'profiles, sharp slope and intercept verified')
