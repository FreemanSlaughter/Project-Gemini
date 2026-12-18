"""Replay clipped charges and the two-mass lower construction in exact units."""
from pathlib import Path
from fractions import Fraction
import sys,json
assert __debug__
def rat(x,y=1):
    q=Fraction(x,y)
    return dict(num=q.numerator,den=q.denominator)
def credit(B,rho,heavy):
    # Three times the unnormalized credit.
    if heavy:
        return 3*max(B)+sum(0 if 3*x<rho else rho if 2*x<rho else 3*(rho-x) for x in B)
    return 3*max(B)+sum(min(3*x,rho) for x in B)
def blocks(left,lo=1,prefix=()):
    for x in range(lo,left):
        yield prefix+(x,)
        yield from blocks(left-x,x,prefix+(x,))
def test():
    if '--red' in sys.argv:
        q=7*credit((6,),12,False)
        assert q+36>7*36,('clip alone, total credit over capacity',rat(q,36))
    if '--red-light' in sys.argv:
        q=2*credit((3,3,3),12,True)
        assert q+36>2*36,('heavy rule alone, total credit over capacity',rat(q,36))
    classes=[]
    for rho in range(3,17):
        S=list(blocks(rho))
        for heavy in (False,True):
            q={B:credit(B,rho,heavy) for B in S}
            assert 0<min(q.values())<=max(q.values())<=4*rho
            # Necessary conditions for membership in R under the selected rule.
            bad=[B for B in S if q[B]<3*rho and
                 (not heavy or 2*max(B)>=rho or 3*min(B)>rho) and
                 (heavy or 2*max(B)<rho or 3*sum(B)>=2*rho)]
            pairs=0
            for D in bad:
                for E in bad:
                    if max(E)<=max(D) and sum(D)+min(E)>=rho:
                        assert min(q[D],q[E])>=2*rho and 2*sum(E)<rho<2*sum(D)
                        pairs+=1
            classes.append(dict(capacity=rho,heavy=heavy,blocks=len(S),max_credit=rat(max(q.values()),3*rho),
                                deficient=len(bad),ordered_deficient_pairs=pairs))
    slots=[]
    for a in range(3):
        for b in range(4):
            if not 0<5*a+3*b<12:continue
            peak=5 if a else 3
            twice=5*a+2*b
            assert twice<=2*peak
            assert (twice==2*peak)==((a,b) in [(2,0),(0,3)])
            slots.append(dict(fives=a,threes=b,price=rat(twice,2),peak=peak))
    dp={(0,0):(0,0)}
    for i in range(25):
        for j in range(49):
            if i+j==0:continue
            dp[i,j]=min((p+t['peak'],d+1) for t in slots
                        if t['fives']<=i and t['threes']<=j
                        for p,d in [dp[i-t['fives'],j-t['threes']]])
    for k in range(1,5):
        assert dp[6*k,12*k]==(27*k,7*k)
    if '--red-six' in sys.argv:
        assert dp[6,12][1]<=6,('six slots at minimum price',dp[6,12])
    return dict(classes=classes,lower_slots=slots,lower_ratio=rat(7,6),upper_ratio=rat(4,3),
                optimum=[dict(k=k,cost=rat(dp[6*k,12*k][0]),slots=dp[6*k,12*k][1]) for k in range(1,5)])
if __name__=='__main__':
    data=test()
    path=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:path.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    assert data==json.loads(path.read_text())
    print('PASS',len(data['classes']),'charge cases,',len(data['lower_slots']),'slot types',data['optimum'])
