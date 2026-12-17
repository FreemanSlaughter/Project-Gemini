"""Exact two-point check on low-conductor slices over F_3.

Family F = H(T^3) + L(T), H monic of degree n/3, W = L'. Claim: for W*
squarefree kernel of W with rad(W) = W* and deg W* <= n/3,
  sum_H mu(F) mu(F+1) = 3^{n/3} mu(W*) / |W*|   (W* != 1).
"""
import itertools
import sys
sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from slice_census import cycle_type, gcd_poly, trim, P


def deriv(F):
    return trim([(i * c) % P for i, c in enumerate(F)][1:])


def mu(F):
    d = deriv(F)
    if not d:
        return 0
    if len(gcd_poly(F, d)) > 1:
        return 0
    return -1 if len(cycle_type(F)) % 2 else 1


def run(n, L, label, pred):
    m = n // 3
    s2 = 0
    s1 = 0
    for tail in itertools.product(range(3), repeat=m):
        F = [0] * (n + 1)
        for i, c in enumerate(tail):
            F[3 * i] = c
        F[n] = 1
        for i, c in enumerate(L):
            F[i] = (F[i] + c) % P
        F1 = F[:]
        F1[0] = (F1[0] + 1) % P
        a, b = mu(F), mu(F1)
        s1 += a
        s2 += a * b
    print(f"n={n} L={L} W={label}: sum mu(F)={s1}  sum mu(F)mu(F+1)={s2}  predicted={pred(3 ** m)}")


if __name__ == "__main__":
    for n in (9, 12, 15):
        # L low-to-high coefficients. W = L'.
        run(n, [0, 0, 1], "2T (linear)", lambda X: -X / 3)
        run(n, [0, 1, 1], "2T+1 (linear)", lambda X: -X / 3)
        run(n, [0, 1, 0, 0, 1], "T^3+1=(T+1)^3, W*=T+1", lambda X: -X / 3)
        run(n, [0, 1, 1, 0, 1], "T^3+2T+1 (irreducible)", lambda X: -X / 27)
        run(n, [0, 0, 1, 0, 1], "T^3+2T=T(T+1)(T+2)", lambda X: -X / 27)
        run(n, [0, 0, 2, 0, 1], "T^3+T=T(T^2+1)", lambda X: X / 27)
