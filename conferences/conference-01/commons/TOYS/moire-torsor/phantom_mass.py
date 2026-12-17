"""Mass of the P_3 reservoir for the one-step odd-only phantom.

Units: generic prime density = 1, P_3 density dy dy' / (y y' (1-y-y'))
on unordered pairs of the two smallest relative degrees.
Reservoir S-(L): y < y' < 1-2L, y + y' > L (two visible primes, product
and cofactor invisible at level L). Phantom kills all primes iff mass >= 1.
"""
import math


def mass(L, N=4000):
    top = 1 - 2 * L
    lo = L / 2
    if top <= lo:
        return 0.0
    tot = 0.0
    h = (top - lo) / N
    for i in range(N):
        yp = lo + (i + 0.5) * h
        a = max(L - yp, 1e-12)
        b = yp
        if b <= a:
            continue
        # inner integral of 1/(y (c - y)) dy, c = 1 - yp, closed form
        c = 1 - yp
        inner = (math.log(b / (c - b)) - math.log(a / (c - a))) / c
        tot += inner / yp * h
    return tot


if __name__ == "__main__":
    for L in [1 / 3, 0.34, 0.345, 0.35, 0.355, 0.36, 0.37, 0.38, 0.39, 0.4]:
        print(f"L={L:.4f} mass={mass(L):.4f}")
    lo, hi = 1 / 3, 0.4
    for _ in range(50):
        mid = (lo + hi) / 2
        if mass(mid) > 1:
            lo = mid
        else:
            hi = mid
    print(f"mass = 1 at L = {lo:.5f}")
