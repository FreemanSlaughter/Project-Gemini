"""Exact scalar checks for odd Laplace rates. The analytic argument is on paper."""
import argparse
import json
from fractions import Fraction as Q
from math import factorial, prod, comb
from pathlib import Path


def packet(x):
    return {'num': x.numerator, 'den': x.denominator}


def certify(red):
    low = Q(19,10)*(Q(7,10)-Q(1,25))*(1-Q(128,1000**2))-Q(5,4)
    high = sum(Q(64,5)**j/factorial(j) for j in range(13))-48*9*33
    assert low > 0 and high > 0
    rows = []
    for n in range(1,33):
        rates = list(range(1,n+1)) if red else list(range(1,2*n,2))
        residues = [prod((Q(u*u,u*u-t*t) for u in rates if u!=t), start=Q(1))
                    for t in rates]
        assert sum(residues) == 1
        for v in (Q(2,3), Q(8), Q(17)):
            den = [1+(v/t)**2 for t in rates]
            assert sum(b/d for b,d in zip(residues,den)) == 1/prod(den)
        top = max(t*abs(b) for t,b in zip(rates,residues))
        if top>4:
            raise SystemExit(f'n={n}, scaled residue {top} exceeds 4')
        if not red:
            assert (n+1)*comb(2*n,n)**2 <= 16**n
            for j,(t,b) in enumerate(zip(rates,residues),1):
                assert b == Q((-1)**(j-1)*4*prod(rates)**2,
                              4**n*t*factorial(n-j)*factorial(n+j-1))
        rows.append({'n':n,'scaled_peak':packet(top)})
    return {'low_margin':packet(low),'high_margin':packet(high),'rows':rows}


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--red', action='store_true')
    p.add_argument('--write', action='store_true')
    args=p.parse_args()
    data=certify(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if data!=json.loads(path.read_text()):
        raise SystemExit('table mismatch')
    print('PASS',len(data['rows']),'orders')
