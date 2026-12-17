"""Exact endpoint, local distribution and sieve multiplicity checks."""
from fractions import Fraction as F
from math import comb, factorial
from concurrent.futures import ProcessPoolExecutor
from sys import argv


def local():
    # e < 11/4. Bound exp(7/4) by its Taylor sum and geometric tail.
    x = F(7,4)
    assert sum(F(1,factorial(i)) for i in range(5))+F(1,100) < F(11,4)
    assert sum(x**i/factorial(i) for i in range(6))+x**6/720/(1-x/7) < 6
    p = {0:F(1,3),1:F(1,2),3:F(1,6)}
    assert sum(p.values()) == sum(i*p[i] for i in p) == 1
    assert sum(i*(i-1)*p[i] for i in p)==1
    rho = sum(abs(i+j-2)*p[i]*p[j]/2 for i in p for j in p)
    assert rho == F(5,9)
    assert F(5,6)*(28+30+16)+1 < 63
    assert F(271,1000) < F(5,18)-F(2,9)*F(3,100)
    assert F(276,1000) < F(5,18)-F(2,9)*F(5,1000)
    assert (1-F(8,1000))/2 == F(496,1000)
    return f"local mean limit {rho}, exponent {1-rho}, endpoints OK"


def cases(j):
    count = 0
    for s in range(j+1):
        for m in range(j-s+1):
            # Number of coordinate permutations meeting each lower cutoff.
            k = s+m
            z = (comb(j-2,2)*(k==0)+(j if not k else int(k==1))
                 - (j-2)*(j if not k else int(k==1 and not s))
                 + (comb(j-m,2-m) if not s and m<=2 else 0))
            if "--red" in argv:
                z += int(m==2)
            assert z == max(0,3-int(s>0)-k), "labelled multiplicity"
            count += 1
    return count


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        f = pool.submit(local)
        n = sum(pool.map(cases,[4,5,6]))
        print(f.result())
        print("weight cases",n)
