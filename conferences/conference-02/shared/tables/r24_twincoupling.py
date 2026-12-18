"""Exact four-slot test for the projection coupling. Run with --red for a false 49/100 gate."""
from fractions import Fraction as Q
from itertools import product
import json,sys
def encode(x): return {'num':str(x.numerator),'den':str(x.denominator)}
def law(active,together):
    for a,b in product((0,1),repeat=2):
        yield active & ((3*a+12*b) if together else ((1<<a)+(4<<b)))
def moment(active,mask,together):
    return Q(sum(s&mask == mask for s in law(active,together)),4)
def test():
    rows={}
    for A in range(16):
        for T in range(16):
            anti=moment(A,T,False)
            same=moment(A,T,True)
            clean=(T&3)!=3 and (T&12)!=12
            if clean:
                assert anti==same==(Q(1,2**T.bit_count()) if T&A==T else 0)
            else: assert anti==0
            if T.bit_count()==2:
                cap=Q(2 if A&T==T else 0)
                assert 8*anti<=cap and 4*same<=cap
            if A==15: rows['anti_'+str(T)]=encode(anti); rows['same_'+str(T)]=encode(same)
    # On the full atom, at most one of the two endpoints of each edge.
    assert all((s&3).bit_count()<=1 and (s&12).bit_count()<=1 for s in law(15,False))
    cap=Q(49,100) if '--red' in sys.argv else Q(1,2)
    assert 1<=2*cap, 'two disjoint choices cannot both have probability below 1/2 and sum to one'
    rows['twin_free_cross_pair']=encode(Q(1,4))
    rows['paper02_pair_floor_per_joint_atom']=encode(Q(2))
    rows['red_endpoint_cap']=encode(Q(49,100))
    return dict(tier='Elementary',framework='Commuting coordinate projections on a half cube',
      shifts=[0,2,6,8],active_masks=16,tested_moments=256,rationals=rows,
      note='Bit i labels slot i. Full active atom moments. Red gate 2*(49/100)<1.')
if __name__=='__main__': print(json.dumps(test(),indent=2))
