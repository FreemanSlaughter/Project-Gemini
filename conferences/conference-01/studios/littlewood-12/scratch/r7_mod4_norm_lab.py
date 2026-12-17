#!/usr/bin/env python3
"""Round 7 Island 1 Lab: Mod-4 / Mod-16 Norm Representation Histogram on B_d.

Pure Python 3 standard library. Uses Cantor-Zassenhaus (DDF + EDF) over F_3[X]
to factor F(X) = X h(X)^2 - 1 (h = U^6 + X V^3, deg U = d monic, deg V < 2d)
for d = 1 (n = 13, 27 pairs) and d = 2 (n = 25, 729 pairs).
Splits S_j = sum_{sqfree (U,V)} sum_{D|F, deg D = j} (h/D) into:
  - S_j^{odd}  (D has at least one odd-degree prime factor)
  - S_j^{even} (every prime factor of D has even degree)
Checks Afterglow 001 (L^1 over D with odd prime), Photon 002 (termwise 0 mod 4
for 1 <= j <= d), Photon 003 (F_9 quartic cancellation on S_j^{even}), and
isolates the first nonzero mod-4 layer!
"""

import random
import time


def p_trim(a):
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def p_add(a, b):
    na, nb = len(a), len(b)
    n = na if na >= nb else nb
    out = [0] * n
    for i in range(n):
        va = a[i] if i < na else 0
        vb = b[i] if i < nb else 0
        out[i] = (va + vb) % 3
    return p_trim(out)


def p_sub(a, b):
    na, nb = len(a), len(b)
    n = na if na >= nb else nb
    out = [0] * n
    for i in range(n):
        va = a[i] if i < na else 0
        vb = b[i] if i < nb else 0
        out[i] = (va - vb) % 3
    return p_trim(out)


def p_mul(a, b):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] = (out[i + j] + ca * cb) % 3
    return p_trim(out)


def p_divmod(a, b):
    a = list(a)
    db = len(b) - 1
    inv_lc = b[-1]
    if len(a) - 1 < db:
        return (), p_trim(a)
    q = [0] * (len(a) - db)
    for shift in range(len(a) - 1 - db, -1, -1):
        coef = (a[shift + db] * inv_lc) % 3
        if coef:
            q[shift] = coef
            for j in range(db + 1):
                a[shift + j] = (a[shift + j] - coef * b[j]) % 3
    return p_trim(q), p_trim(a)


def p_mod(a, b):
    return p_divmod(a, b)[1]


def p_monic(a):
    if not a:
        return ()
    inv = a[-1]
    return a if inv == 1 else tuple((c * inv) % 3 for c in a)


def p_gcd(a, b):
    while b:
        a, b = b, p_mod(a, b)
    return p_monic(a)


def p_powmod(a, e, m):
    res = (1,)
    base = p_mod(a, m)
    while e > 0:
        if e & 1:
            res = p_mod(p_mul(res, base), m)
        base = p_mod(p_mul(base, base), m)
        e >>= 1
    return res


def p_pow(a, e):
    res = (1,)
    base = a
    while e > 0:
        if e & 1:
            res = p_mul(res, base)
        base = p_mul(base, base)
        e >>= 1
    return res


def p_jacobi(a, b):
    """Exact quadratic Jacobi symbol (a / b) in F_3[X] for nonzero monic b."""
    a = p_mod(a, b)
    sign = 1
    while len(b) > 1:
        if not a:
            return 0
        da = len(a) - 1
        db = len(b) - 1
        lc = a[-1]
        if lc == 2 and (db & 1):
            sign = -sign
        a_monic = a if lc == 1 else tuple((c * lc) % 3 for c in a)
        if (da & 1) and (db & 1):
            sign = -sign
        a, b = p_mod(b, a_monic), a_monic
    return sign


def factor_sqfree_monic(f, rng):
    """Exact Cantor-Zassenhaus factorization of squarefree monic f in F_3[X]."""
    f = p_monic(f)
    factors = []
    # Distinct-degree factorization
    k = 1
    x_pow = (0, 1)  # X^{3^0} mod f
    X = (0, 1)
    while len(f) - 1 >= 2 * k:
        # Compute x_pow = x_pow^3 mod f
        x_pow = p_powmod(x_pow, 3, f)
        g = p_gcd(p_sub(x_pow, X), f)
        if len(g) > 1:
            # Equal-degree factorization of g into degree-k irreducibles
            stack = [g]
            exp = (3 ** k - 1) // 2
            while stack:
                h = stack.pop()
                dh = len(h) - 1
                if dh == k:
                    factors.append(h)
                    continue
                # Pick random polynomial of deg < dh
                while True:
                    a = p_trim([rng.randrange(3) for _ in range(dh)])
                    if not a:
                        continue
                    d1 = p_gcd(a, h)
                    if 0 < len(d1) - 1 < dh:
                        stack.append(d1)
                        stack.append(p_divmod(h, d1)[0])
                        break
                    t = p_sub(p_powmod(a, exp, h), (1,))
                    d2 = p_gcd(t, h)
                    if 0 < len(d2) - 1 < dh:
                        stack.append(d2)
                        stack.append(p_divmod(h, d2)[0])
                        break
            f = p_divmod(f, g)[0]
            x_pow = p_mod(x_pow, f)
        k += 1
    if len(f) > 1:
        factors.append(f)
    return factors


def monic_polys(d):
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


def all_polys_lt(d):
    out = []
    for x in range(3 ** d):
        c = []
        v = x
        for _ in range(d):
            c.append(v % 3)
            v //= 3
        out.append(p_trim(c))
    return out


def run_box(d):
    t0 = time.time()
    rng = random.Random(20261215 + d)
    X = (0, 1)
    n = 12 * d + 1
    half = 6 * d
    S_all = [0] * (n + 1)
    S_odd = [0] * (n + 1)
    S_even = [0] * (n + 1)
    # Per-divisor signed sums by degree for L^1 and mod-4 checks
    per_D_sum = {}  # D -> [sum_sign, has_odd_prime]
    sqfree = 0
    twins = 0
    r_sum = 0
    r_hist = {}
    omega_hist = {}
    # Also track per-U totals for structural inspection
    u_r_mod4 = {}

    for U in monic_polys(d):
        U6 = p_pow(U, 6)
        u_acc = 0
        for V in all_polys_lt(2 * d):
            h = p_add(U6, p_mul(X, p_pow(V, 3)))
            F = p_sub(p_mul(X, p_mul(h, h)), (1,))
            if len(p_gcd(F, U)) > 1:
                continue
            sqfree += 1
            facs = factor_sqfree_monic(F, rng)
            # Check exact product reconstruction
            prod_check = (1,)
            for P in facs:
                prod_check = p_mul(prod_check, P)
            assert prod_check == p_monic(F), "Factorization check failed"
            om = len(facs)
            assert om % 2 == 1, f"Even omega={om} found!"
            omega_hist[om] = omega_hist.get(om, 0) + 1
            if om == 1:
                twins += 1

            # Signs chi_P = (h / P)
            p_info = [(P, len(P) - 1, p_jacobi(h, P)) for P in facs]
            # Verify (h / F) == +1
            tot_sign = 1
            for _, _, s in p_info:
                tot_sign *= s
            assert tot_sign == 1, f"(h/F)={tot_sign} != 1!"

            # Compute r(f)
            prod_1s = 1
            for _, _, s in p_info:
                prod_1s *= (1 + s)
            r_val = prod_1s // 2
            r_sum += r_val
            u_acc += r_val
            r_hist[r_val] = r_hist.get(r_val, 0) + 1
            if om == 1:
                assert r_val == 1
            else:
                assert r_val % 4 == 0

            # Enumerate all 2^om divisors D | F
            # Represent subset iteratively: list of (D_poly, deg, sign, has_odd)
            divs = [((1,), 0, 1, False)]
            for P, dp, sp in p_info:
                is_odd = (dp % 2 == 1)
                new_divs = []
                for D_poly, deg_d, s_d, ho in divs:
                    new_divs.append((p_mul(D_poly, P), deg_d + dp, s_d * sp, ho or is_odd))
                divs.extend(new_divs)

            # Verify sum_{deg D <= 6d} (h/D) == r(f)
            r_check = 0
            for D_poly, deg_d, s_d, ho in divs:
                S_all[deg_d] += s_d
                if ho:
                    S_odd[deg_d] += s_d
                else:
                    S_even[deg_d] += s_d
                if deg_d <= half:
                    r_check += s_d
                    if deg_d > 0:
                        ent = per_D_sum.get(D_poly)
                        if ent is None:
                            per_D_sum[D_poly] = [s_d, ho, deg_d]
                        else:
                            ent[0] += s_d
            assert r_check == r_val, f"Divisor sum {r_check} != r(f)={r_val}"
        u_r_mod4[U] = u_acc

    dt = time.time() - t0
    print(f"=== B_{d} (n={n}, |B_d|={3**(3*d)}, elapsed={dt:.2f}s) ===")
    print(f"  sqfree={sqfree} (mod4={sqfree%4}), twins={twins} (mod4={twins%4}, mod16={twins%16})")
    print(f"  sum r(f)={r_sum} (mod4={r_sum%4}, mod16={r_sum%16})")
    print(f"  omega_hist={dict(sorted(omega_hist.items()))}")
    print(f"  r_hist={dict(sorted(r_hist.items()))}")
    # Verify Photon 002 termwise mod 4 for 1 <= j <= d
    termwise_bad_odd = 0
    termwise_bad_even = 0
    l1_odd = [0] * (half + 1)
    l1_even = [0] * (half + 1)
    nonzero_mod4_D = [0] * (half + 1)
    nonzero_mod4_D_odd = [0] * (half + 1)
    nonzero_mod4_D_even = [0] * (half + 1)
    for D_poly, (val, ho, deg_d) in per_D_sum.items():
        if ho:
            l1_odd[deg_d] += abs(val)
        else:
            l1_even[deg_d] += abs(val)
        if val % 4 != 0:
            nonzero_mod4_D[deg_d] += 1
            if ho:
                nonzero_mod4_D_odd[deg_d] += 1
            else:
                nonzero_mod4_D_even[deg_d] += 1
        if deg_d <= d:
            if ho and val != 0:
                termwise_bad_odd += 1
            if (not ho) and (val % 4 != 0):
                termwise_bad_even += 1
    print(f"  Check 001/002 (1<=j<=d): odd-prime D nonzero={termwise_bad_odd}, even-only D !=0 mod4={termwise_bad_even}")

    # Verify S_j symmetry S_j == S_{n-j}
    for j in range(half + 1):
        assert S_all[j] == S_all[n - j], f"Symmetry failed at j={j}"

    print("  Layer table (j = 0 .. 6d):")
    print("    j |   S_j (mod4) | S_odd (mod4) | S_even (mod4) | L1_odd | L1_even | #D!=0(4) [odd,even]")
    cum = 0
    for j in range(half + 1):
        cum += S_all[j]
        print(
            f"   {j:2d} | {S_all[j]:6d} ({S_all[j]%4})  | {S_odd[j]:6d} ({S_odd[j]%4})  |"
            f" {S_even[j]:6d} ({S_even[j]%4})   | {l1_odd[j]:6d} | {l1_even[j]:7d} |"
            f" {nonzero_mod4_D[j]:4d} [{nonzero_mod4_D_odd[j]},{nonzero_mod4_D_even[j]}]"
        )
    print(f"  Sum_{'{j=0..6d}'} S_j = {cum} (matches r_sum={r_sum})")
    # Check per-U breakdown mod 4
    u_mod4_counts = {}
    for U, val in u_r_mod4.items():
        u_mod4_counts[val % 4] = u_mod4_counts.get(val % 4, 0) + 1
    print(f"  Per-U sum r(f) mod 4 distribution: {dict(sorted(u_mod4_counts.items()))}")
    if d == 1:
        print("  Per-U exact totals at d=1:", {U: v for U, v in sorted(u_r_mod4.items())})


if __name__ == "__main__":
    run_box(1)
    run_box(2)
