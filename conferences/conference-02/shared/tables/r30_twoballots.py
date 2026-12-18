"""Replay the explicit ballot budgets. The red run removes two bits."""
from fractions import Fraction as Q
from pathlib import Path
import json
import argparse

def certificate(red):
    bits=174 if red else 176
    first=32*2*6*3*9*2**14
    second=2**14*37*2**11*2**54*64
    margins=dict(
        center=bits-160-47*Q(7,80)-10,
        bridge=2**28-32**4*6**3,
        first=2**29-first,
        second=2**91-second,
        bins=36-12-1-18-2,
        exponential=2**54-Q(11,4)**36,
        deficit=2**11-12**3,
        integral=64-1-2/(Q(3,4)*Q(7,5)-1),
        taper=2**23-630*16*8**3,
        ratio=(Q(99,100)*Q(14425,10000))**2-2,
        moments=2**21-2*100**3,
        total=160-(60+21+7+56+1+2+4+2+2),
        cap=1-Q(7,80)-Q(3,4),
        prime=1-Q(17,24)-Q(1,512)-Q(2,1024)-Q(197,2**22)-Q(321,80*4096)-Q(2,7))
    for key,v in margins.items():
        if v<=0:
            raise SystemExit('FAIL: '+key)
    if not (2*4**3==2**7 and 2*2**3==2**4 and 29+91==2*60
            and 2**28*2**10*16==2**42 and 2**48*16**2==2**56):
        raise SystemExit('scalar identity failed')
    margins['cap_multiplier']=Q(1,2**bits)
    return dict(tier="Exact rational arithmetic",framework="B.6 center on full simplex under uniform cap and one ordinary test",
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in margins.items()})

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    args=p.parse_args()
    data=certificate(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit('replay mismatch')
    print('PASS',len(data['rationals']),'entries, final margin',data['rationals']['prime'])
