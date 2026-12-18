"""Odd factor counts at a rough shift. Integer interval recurrences only."""
from collections import deque
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
import json
import sys

sieve_bounds = run_path(str(Path(__file__).with_name('verify_capped.py')))['sieve_bounds']
SCALE = 10**22
DEGREE = 36
ROWS = {3440: (23, 52, 9), 3443: (21, 52, 9),
        3478: (19, 52, 9), 3976: (17, 35, 6)}


def coefficients(rows=ROWS):
    # Item j-1 stores an integer polynomial for SCALE*c_j and a uniform error.
    zero = ([0]*(DEGREE+1), 0)
    init = [([SCALE]+[0]*DEGREE, 0)] + [zero]*22
    history = deque([init]*2)
    for i in range(4, 2*max(rows)):
        row = init[:1]
        for j in range(2, 24):
            if 2*j > i:
                row.append(zero)
                continue
            rhs, eps = history[0][j-2]
            prev, err = history[-1][j-1]
            p = [sum(prev)]
            residual = 0
            for l in range(DEGREE):
                a, b = divmod(rhs[l]-l*p[l], (i-2)*(l+1))
                p.append(a)
                residual += b
            residual += abs(DEGREE*p[-1]-rhs[-1])
            err += (eps+residual+i-3)//(i-2)
            row.append((p, err))
        history.popleft()
        history.append(row)
        if (i+1)%2 == 0 and (i+1)//2 in rows:
            yield (i+1)//2, [Q(sum(p)-e,SCALE) for p,e in row]


def run():
    cert = {}
    M = Q(20071443, 10**7)
    for t, values in coefficients():
        b, n, d = ROWS[t]
        lo, _, hi = sieve_bounds(n, d, 22)
        f = Q(lo*10**12//1, 10**12)
        F = Q(-(-hi*10**12//1), 10**12)
        total = sum(values[:b:2])
        lower = Q(total*10**7//1, 10**7)
        theta = Q(1,2) - Q(n,d*t) - Q(1,10**8)
        gap = theta*M*f + lower/t - 2*F
        assert theta + Q(n,d*t) < Q(1,2) and gap > 0
        print(t,b,n,d,f*10**12,F*10**12,lower*10**7,gap*10**9//1)
        for key,v in dict(b=Q(b), s=Q(n,d), theta=theta, moment=M, f=f, F=F,
                          sum_lower=lower, gap=gap).items():
            cert[f'{t}_{key}'] = dict(num=str(v.numerator),den=str(v.denominator))
    assert len(cert) == 8*len(ROWS)
    return dict(tier='Exact rational and integer recurrences',
                framework='Polymath 8b Thm 2.8 and auxiliary linear sieve',
                note='f and F denote bounds after division by 2 exp(gamma).',
                rationals=cert)


if __name__ == '__main__':
    result = run()
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
