"""Chen threshold and one-sided parity thresholds. No input data."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from mpmath import iv
import numpy as np


def parity():
    # At grid i/h enclose I_j by integrating I_(j-1)(v)/v on unit cells.
    h, scale = 20000, 10**12
    x = np.arange(h, 25*h+1, dtype=np.int64)
    lo = hi = np.full_like(x, scale)
    P, Q = np.zeros_like(x), np.zeros_like(x)
    out = []
    for j in range(2, 16):
        lo = np.r_[np.zeros(h+1, dtype=np.int64), np.cumsum(lo[:-1]//x[1:])][0:len(x)]
        hi = np.r_[np.zeros(h+1, dtype=np.int64),
                   np.cumsum((hi[1:]+x[:-1]-1)//x[:-1])][0:len(x)]
        if j == 3:
            three = lo.copy()
        if j >= 5 and j%2:
            P += hi
        if j >= 4 and not j%2:
            Q += lo
        if j in (5, 7, 9, 11):
            index = 227*h//20-h
            out.append(f'I{j}(11.35) [{lo[index]}, {hi[index]}] / {scale}')
        if j == 4:
            out.append('I4 lower / 1e12 for 13,16,20: '+
                       str([int(lo[t*h-h]) for t in (13,16,20)]))
        if j == 2:
            two = lo.copy()
    i = 227*h//20-h
    theta = Fraction(553, 2000)
    def index(v):
        return int(v*h)-h
    z = theta*Fraction(227,20)
    margin = int(two[index(z)] - 2*P[i])
    out.append(f'odd lower {margin} / {scale}')
    for t in (11,12):
        a = (theta*t-1)
        v = index(t-1)
        out.append(f'derivative test at {t}: {float((t-1)*theta/a):.6f} vs '
                   f'lower {2*Q[v]/scale:.6f}')
    for t in (7,8,9,10,11,12,13,14):
        out.append(f'twin cell {t}: I3 lower {int(three[index(t)])} / {scale}')
    return '\n'.join(out)


def chen():
    iv.dps = 23
    R, L = iv.mpf, iv.log
    one = R(1)
    # Positive nodes of Gauss-Legendre 8, verified by sign changes.
    nodes = []
    def poly(x):
        return 6435*x**8-12012*x**6+6930*x**4-1260*x**2+35
    for y in ['.1834346424956498', '.5255324099163290',
              '.7966664774136267', '.9602898564975362']:
        l, r = R(y)-R('1e-15'), R(y)+R('1e-15')
        assert poly(l)*poly(r) < 0
        x = R([l.a,r.b])
        der = (51480*x**7-72072*x**5+27720*x**3-2520*x)/128
        weight = 2/((1-x*x)*der**2)
        nodes.extend([(x,weight),(-x,weight)])

    def integral(f, l, r):
        if r <= l:
            return R(0)
        assert l < r
        n = int(float((r-l).mid)*65)+1
        assert (r-l)/n < R('.016')
        dx = (r-l)/(2*n)
        acc = sum(w*f(l+(2*i+1+x)*dx) for i in range(n) for x,w in nodes)
        return dx*acc + R(['-0.00000006','0.00000006'])

    def p(v):
        return L(v-2)/(v-1)
    def i3(x):
        return integral(p,3,x)
    def C(s,b):
        a = th/s
        return (s/(s-1)*(1-integral(lambda v:L(v-2)/(s-v),3,s-1))
                - (L((1-a-b)/b)+i3((1-a)/b))/(1-a))
    def D(s,b):
        a,y = th/s,b/(1-b)
        return (L((1-b-a)/a)-th*(1-b)/(th-b)
                +integral(lambda u:L((1-y-u)/y)/(u*(1-u)),a/(1-b),1-2*y))
    def N(s,b):
        a = th/s
        main = L(s-1)+integral(lambda v:p(v)*L((s-1)/v),3,s-1)
        cost = L((s-1)*b/(th-b))+integral(
            lambda v:p(v)*L((s-1)*(s-v)/v),3,s-1)
        sw = integral(lambda t:L((1-t-b)/b)/(t*(1-t)),a,b)+integral(
            lambda v:p(v)*L((1-a)*(1-b*v)/(a*b*v)),3,(1-a)/b)
        return main-(cost+sw)/2-i3(1/b)
    th = R('.47271')
    l,r = one/4,one/3
    out = []
    for row in ['4.57 5.43 .285 .304','5.02 5.20 .295 .299',
                '5.11 5.16 .297 .2982','5.137 5.149 .2976 .29791',
                '5.1425 5.1455 .29775 .29782']:
        s,S,b,B = map(R,row.split())
        vals = C(s,l),C(S,r),D(s,b),D(S,B)
        assert vals[0]>0 and vals[1]<0 and vals[2]>0 and vals[3]<0, vals
        l,r = b,B
        out.append(row+' signs '+ ' '.join(f'{float(x.mid):+.7f}' for x in vals))
    ds = max(abs(C(s,B)),abs(C(S,b)))/(2*s)
    db = max(abs(D(S,b)),abs(D(s,B)))/(2*b*(1-b))
    s0,b0 = R('5.1444'),R('.297797')
    assert s<s0<S and b<b0<B
    val = N(s0,b0)
    upper = val+ds*(S-s)+db*(B-b)
    out.append(f'N low {val}, ceiling {upper}')
    assert upper<0
    th = R('.47272')
    val = N(s0,b0)
    out.append(f'N high {val}')
    assert val>0
    return '\n'.join(out)


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=2) as pool:
        a = pool.submit(parity)
        b = pool.submit(chen)
        print(a.result())
        print(b.result())
