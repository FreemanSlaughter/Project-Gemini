#!/usr/bin/env python3
"""Exact F_3[T] Analogue of the Z[sqrt(-2)] -> SL_2 -> F_2 Rank Reduction.

Pure Python 3 standard library (no pip packages required, RAM < 100 MiB).
For odd degree n = 2k + 1 and 1-rough monic f == 1 mod (T^3 - T) in F_3[T]:
- b1(f) in F_2 counts primitive reps f = A^2 + T*B^2 (A, B monic, gcd(A,B)=1) mod 2.
- b2(f+1) in F_2 counts primitive reps f+1 = T*D^2 - C^2 (C, D monic, gcd(C,D)=1) mod 2.
Verifies zero mismatches against true twin primality for odd prime degrees n = 5, 7, ...
and computes rank_{F_2}(R_n) of the 3^(k-1) x 3^(k-1) matrix R_n(q_hi, q_lo) = b1(f)*b2(f+1).
"""

import argparse
from collections import defaultdict


def poly_trim(p):
    p = [c % 3 for c in p]
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def poly_deg(p):
    return len(p) - 1


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = (va + vb) % 3
    return poly_trim(out)


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = (va - vb) % 3
    return poly_trim(out)


def poly_mul(a, b):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] = (out[i + j] + ca * cb) % 3
    return poly_trim(out)


def poly_divmod(a, b):
    a = list(a)
    db = len(b) - 1
    inv_lc = b[-1]
    if len(a) - 1 < db:
        return (), poly_trim(a)
    q = [0] * (len(a) - db)
    for shift in range(len(a) - 1 - db, -1, -1):
        coef = (a[shift + db] * inv_lc) % 3
        if coef:
            q[shift] = coef
            for j in range(db + 1):
                a[shift + j] = (a[shift + j] - coef * b[j]) % 3
    return poly_trim(q), poly_trim(a)


def poly_mod(a, b):
    return poly_divmod(a, b)[1]


def poly_gcd(a, b):
    while b:
        a, b = b, poly_mod(a, b)
    if not a:
        return ()
    inv_lc = a[-1]
    return tuple((c * inv_lc) % 3 for c in a)


def monic_polys_of_deg(d):
    out = []
    for x in range(3 ** d):
        c = []
        v = x
        for _ in range(d):
            c.append(v % 3)
            v //= 3
        c.append(1)
        out.append(tuple(c))
    return out


def monic_polys_le(max_d):
    out = []
    for d in range(max_d + 1):
        out.extend(monic_polys_of_deg(d))
    return out


def irreducibles_up_to(max_d):
    all_irreds = []
    for d in range(1, max_d + 1):
        for p in monic_polys_of_deg(d):
            divisible = False
            for q in all_irreds:
                if poly_deg(q) * 2 > d:
                    break
                if not poly_mod(p, q):
                    divisible = True
                    break
            if not divisible:
                all_irreds.append(p)
    return all_irreds


def is_irreducible(p, small_irreds):
    dp = poly_deg(p)
    if dp <= 0:
        return False
    for q in small_irreds:
        if poly_deg(q) * 2 > dp:
            break
        if not poly_mod(p, q):
            return False
    return True


def gf2_rank(rows):
    """Exact rank over F_2 for list of integer bitmasks."""
    basis = {}
    for r in rows:
        x = r
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


def run_degree(n):
    assert n >= 5 and n % 2 == 1, "Need odd degree n >= 5"
    k = (n - 1) // 2
    t_poly = (0, 1)
    t3_minus_t = (0, 2, 0, 1)

    # Tabulate primitive representations A^2 + T*B^2 and T*D^2 - C^2
    b1_count = defaultdict(int)
    b2_count = defaultdict(int)
    a_cands = monic_polys_le(k)
    b_cands = monic_polys_of_deg(k)

    for b in b_cands:
        tb2 = poly_mul(t_poly, poly_mul(b, b))
        for a in a_cands:
            if poly_deg(poly_gcd(a, b)) > 0:
                continue
            a2 = poly_mul(a, a)
            f_plus = poly_add(a2, tb2)
            f_minus = poly_sub(tb2, a2)
            b1_count[f_plus] += 1
            b2_count[f_minus] += 1

    small_irreds = irreducibles_up_to(n // 2)
    h = 3 ** (k - 1)
    mismatches = 0
    twins = 0
    ones = 0
    phi_sum = 0
    phi_del_sum = 0
    rows_bits = [0] * h

    for q_idx, q in enumerate(monic_polys_of_deg(2 * k - 2)):
        # Split q = T^(2k-2) + T^(k-1)*q_hi + q_lo
        q_lo = q_idx % h
        q_hi = q_idx // h
        f = poly_add((1,), poly_mul(t3_minus_t, q))
        f1 = poly_add(f, (1,))
        r1 = b1_count[f]
        r2 = b2_count[f1]
        e_bit = (r1 % 2) & (r2 % 2)
        phi = r1 * r2 * (3 - r1 - r2)
        true_twin = 1 if (is_irreducible(f, small_irreds) and is_irreducible(f1, small_irreds)) else 0
        if e_bit != true_twin:
            mismatches += 1
        assert phi <= true_twin, f"Twin floor violated at {f}: phi={phi}, twin={true_twin}"
        twins += true_twin
        ones += e_bit
        phi_sum += phi
        if not true_twin:
            phi_del_sum += phi
        if e_bit:
            rows_bits[q_hi] |= 1 << q_lo

    rk = gf2_rank(rows_bits)
    print(f"=== F_3[T] SL_2(F_9[T]) Parity & Quadratic Twin Floor: n={n} (k={k}, H={h}x{h}) ===")
    print(f"  1-rough pairs: {h * h}, true twins: {twins}, parity-1 hits: {ones}, mismatches: {mismatches}")
    print(f"  rank_F2(R_{n}) = {rk} / {h}")
    print(f"  Quadratic Twin Floor sum Phi(f) = {phi_sum} (true twins = {twins}, twin-deleted = {phi_del_sum})")


def main():
    parser = argparse.ArgumentParser(description="F_3[T] SL_2 Parity Rank Lab")
    parser.add_argument("--degrees", default="5,7", help="Odd degrees >= 5")
    args = parser.parse_args()
    for part in args.degrees.split(","):
        run_degree(int(part.strip()))


if __name__ == "__main__":
    main()
