"""Buchstab loss with the elementary majorant one."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
import sys

getcontext().prec = 40


def tail(l):
    # Exact coefficients of the integral plus logs with rational inputs.
    def terms(x, r, sign):
        return (sign/r, x/(r-x))
    c, t = (1-l)/2, F(1,3)
    w = F(1,2)-l
    z = 3-1/c + 2/l-1/w
    err = 0
    for a,b in (terms(l,1-l,1),terms(c,1-l,-1),
                terms(l,F(1),-2),terms(t,F(1),2),
                (1/w-1/l,(l-w)/w)):
        u = (b-1)/(b+1)
        for i in range(1,122,2):
            z += 2*a*u**i/i
        err += 2*abs(a)*abs(u)**123/(123*(1-u*u))
    return z,err


def line(s):
    l = F(s)
    z,e = tail(l)
    if "--red" in sys.argv:
        e += 1
    assert abs(z-1) > e, "undecided cutoff"
    return f"{s} {float(z):.10f} +/- {float(e):.1e} below={z<1}"


def unbalanced(l, r):
    l, r = D(l), D(r)
    def f(x,t):
        return (x/(t-x)).ln()/t
    a, b = r/2, (1-r)/2
    center = f(b,r)-f(a,r)+1/b-1/a+f(l,r)-f(b,r)-f(l,1-r)+f(b,1-r)
    excess = (2/D(".499")-1)*((1-r)/r).ln()
    return f"{l} {r} center={center:.8f} excess={excess:.8f}"


with ThreadPoolExecutor(max_workers=2) as pool:
    for item in pool.map(line,[".37305731",".37305732",".373"]):
        print(item)
print(unbalanced(".299",".45"))
