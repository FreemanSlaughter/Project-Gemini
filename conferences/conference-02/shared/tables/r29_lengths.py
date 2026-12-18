"""Rational checks for the separated length estimates of Appendix B.5.

Analysis of the integrals and the choice of the maximizing real r are on paper.
"""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path


def check(red):
    r, s, beta, d = Q(9, 17), Q(581, 50), Q(9999, 10000), Q(23, 48)
    m = 1024 if red else 2048
    p = r / (1-r)
    cap = (1+1/p)/2
    assert cap == 1/(2*r)
    assert (1-1/p)/2 == 1-cap
    assert cap*(1+r) == 1+1/(2*p)
    # At fixed length the two square roots cost Z^(-1/4p-1/4).
    assert (1/p+1)/4 == cap/2
    # Coefficients of 1 and rho=2^r in the width and dyadic powers.
    assert (1+1/(2*p), -(1+1/p)/2) == (cap*(1+r), -cap)
    # W=YL/h contributes an additional L^((1-1/p)/2) before h=delta/L.
    assert (-2-1/(2*p)+(1-1/p)/2, (1+1/p)/2) == (-cap*(2+r), cap)
    outputs = dict(r=r, power=s, beta=beta, shape=d, moment=Q(m), cap_power=cap,
                   log_gain=cap/2, endpoint_margin=s*d*(1-beta)-Q(1,m))
    for name, width in [('center', beta), ('limit', Q(1))]:
        base = 1+r-1/(s*width)
        assert base > 0
        outputs[name+'_margin'] = base**r.denominator - 2**r.numerator
    for name, value in outputs.items():
        if value <= 0:
            raise SystemExit(f"{name} failed at {value}")
    return {key:dict(num=value.numerator,den=value.denominator) for key,value in outputs.items()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--red',action='store_true')
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    data = check(args.red)
    path = Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text()) != data:
        raise SystemExit('table disagrees')
    print('PASS at 581/50, endpoint margin',data['endpoint_margin'])
