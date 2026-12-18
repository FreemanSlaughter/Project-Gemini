"""Exact endpoint constants for B.6. The red run reduces K to 2^36."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path

def certificate(red):
    m=160
    N=2**m
    K=2**(36 if red else 40)
    d=Q(23,48)
    width=Q((4*K*32*m)**2,N)
    step=Q((m+1)**2,2*m*m)
    rate=Q(100,K)**23 * 2**(15*48)
    if rate>=1:
        raise SystemExit("FAIL: rate loses the fifteen-bit comparison")
    residue=2*(1+1/(2*d))
    S=Q(41,10*2**15)
    margin=2*(Q(7,10)-Q(1,25))*(1-Q(128,1000**2))-Q(5,4)
    A=2/(1-d/100)
    norm=1-Q(1,1000)-4*A*S
    remainder=Q(2*6*27*3,N**19)
    endpoint=6*(2+Q(1,160))*S
    if not (width<=1 and step<1 and residue<Q(41,10) and margin>Q(1,20)
            and A<Q(21,10) and norm>Q(9,10) and A/norm<3
            and 128**128<=N**6 and remainder<Q(1,1024) and endpoint<Q(1,512)):
        raise SystemExit("FAIL: endpoint constants")
    entries=dict(width=width,step=step,rate=rate,residue=residue,S=S,margin=margin,
                 A=A,norm=norm,remainder=remainder,endpoint=endpoint)
    return dict(tier="Exact rational arithmetic",framework="B.6 odd Laplace rates under one ordinary projection, with the center integral left separate",
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in entries.items()})

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--red',action='store_true')
    args=parser.parse_args()
    data=certificate(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit("certificate mismatch")
    print("PASS",len(data['rationals']),"constants",data['rationals']['endpoint'])
