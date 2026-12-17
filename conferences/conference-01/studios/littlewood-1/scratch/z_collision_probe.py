"""Exact collision probe for z_D = first (d + delta) Laurent digits of t_D / D,
where D is monic squarefree of degree d over F_3[T] and t_D^3 == -a T mod D.
"""

from collections import Counter
import time


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_mul(a, b):
    if a == [0] or b == [0]:
        return [0]
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % 3
    return trim(res)


def poly_rem(a, b):
    a = list(a)
    db = len(b) - 1
    inv_lb = b[-1]
    while len(a) - 1 >= db and a != [0]:
        shift = len(a) - 1 - db
        coef = (a[-1] * inv_lb) % 3
        for i in range(db + 1):
            a[shift + i] = (a[shift + i] - coef * b[i]) % 3
        trim(a)
    return a


def poly_gcd(a, b):
    while b != [0]:
        a, b = b, poly_rem(a, b)
    if a != [0]:
        inv = a[-1]
        a = [(x * inv) % 3 for x in a]
    return a


def poly_deriv(c):
    if len(c) <= 1:
        return [0]
    return trim([(i * c[i]) % 3 for i in range(1, len(c))])


def is_sqfree(c):
    # squarefree iff gcd(c, c') == 1
    dp = poly_deriv(c)
    if dp == [0]:
        return False
    return len(poly_gcd(c, dp)) == 1


def solve_cube_root_mod(D, rhs):
    """Solve t^3 == rhs mod D for squarefree monic D of degree d over F_3[T].
    Since x -> x^3 is an F_3-linear bijection on F_3[T]/D, build the d x d matrix
    of cubing and solve!"""
    d = len(D) - 1
    # Columns j = 0..d-1 are T^{3j} mod D
    cols = []
    for j in range(d):
        mon = [0] * (3 * j + 1)
        mon[3 * j] = 1
        r = poly_rem(mon, D)
        r = r + [0] * (d - len(r))
        cols.append(r)
    b = poly_rem(rhs, D)
    b = b + [0] * (d - len(b))
    # Build augmented matrix [M | b] over F_3
    mat = [[cols[j][i] for j in range(d)] + [b[i]] for i in range(d)]
    for col in range(d):
        piv = -1
        for r in range(col, d):
            if mat[r][col] != 0:
                piv = r
                break
        assert piv != -1, f"Singular cubing matrix for D={D}"
        mat[col], mat[piv] = mat[piv], mat[col]
        inv = mat[col][col]  # 1 or 2 in F_3*
        if inv != 1:
            for c in range(col, d + 1):
                mat[col][c] = (mat[col][c] * inv) % 3
        for r in range(d):
            if r != col and mat[r][col] != 0:
                fac = mat[r][col]
                for c in range(col, d + 1):
                    mat[r][c] = (mat[r][c] - fac * mat[col][c]) % 3
    t = [mat[i][d] for i in range(d)]
    return trim(t)


def laurent_digits(num, den, L):
    """First L negative Laurent digits (T^{-1} .. T^{-L}) of num / den, deg(num) < deg(den)."""
    d = len(den) - 1
    # Maintain remainder of degree < d
    rem = num + [0] * (d - len(num))
    digits = []
    # den is monic: den[d] == 1
    for _ in range(L):
        # multiply rem by T: shift right by 1, top coeff is rem[d-1]
        q = rem[d - 1]
        digits.append(q)
        # new_rem[i] = rem[i-1] - q * den[i] mod 3
        new_rem = [0] * d
        for i in range(d):
            prev = rem[i - 1] if i > 0 else 0
            new_rem[i] = (prev - q * den[i]) % 3
        rem = new_rem
    return tuple(digits)


def poly_str(c):
    terms = []
    for i in range(len(c) - 1, -1, -1):
        v = c[i]
        if v == 0:
            continue
        if i == 0:
            terms.append(str(v))
        elif i == 1:
            terms.append("T" if v == 1 else "2T")
        else:
            terms.append(f"T^{i}" if v == 1 else f"2T^{i}")
    return " + ".join(terms) if terms else "0"


def run_probe(max_d=7):
    rhs = [0, 2]  # -T mod 3 (a = 1)
    for d in range(2, max_d + 1):
        t0 = time.time()
        # Collect all monic squarefree D of degree d and their Laurent digits up to d + 3
        L_max = d + 3
        sqfree_list = []
        for idx in range(3 ** d):
            c = [0] * (d + 1)
            v = idx
            for i in range(d):
                c[i] = v % 3
                v //= 3
            c[d] = 1
            if not is_sqfree(c):
                continue
            tD = solve_cube_root_mod(c, rhs)
            z = laurent_digits(tD, c, L_max)
            sqfree_list.append((c, tD, z))
        M = len(sqfree_list)
        stats = []
        for delta in [-1, 0, 1, 2, 3]:
            L = d + delta
            if L <= 0:
                continue
            cnt = Counter(z[:L] for _, _, z in sqfree_list)
            Cd = sum(v * v for v in cnt.values())
            off = Cd - M
            max_m = max(cnt.values())
            # Compare off to random expected M*(M-1) / 3^L
            rand_off = M * (M - 1) / (3 ** L)
            stats.append(f"del={delta:+d}: C={Cd}(off={off}, rand={rand_off:.1f}, maxm={max_m})")
        print(f"d={d} (M={M:4d}, {time.time()-t0:.2f}s): " + " | ".join(stats))
        if d == 6:
            # Inspect colliding pairs at delta = 2 (where deg H <= d - 3 = 3)!
            by_z = {}
            for c, tD, z in sqfree_list:
                by_z.setdefault(z[:d + 2], []).append((c, tD))
            pairs = [(v[0], v[1]) for v in by_z.values() if len(v) >= 2]
            print(f"  Sample d=6 collisions at delta=+2 (count={len(pairs)}):")
            for (D, tD), (E, tE) in pairs[:5]:
                G = trim([(E[i] - D[i]) % 3 for i in range(d + 1)])
                H1 = poly_mul(tD, E)
                H2 = poly_mul(tE, D)
                m_len = max(len(H1), len(H2))
                H = trim([((H1[i] if i < len(H1) else 0) - (H2[i] if i < len(H2) else 0)) % 3 for i in range(m_len)])
                g_de = poly_gcd(D, E)
                print(f"    D={poly_str(D)} | E={poly_str(E)} | deg(G)={len(G)-1} deg(H)={len(H)-1} gcd(D,E)={poly_str(g_de)}")


if __name__ == "__main__":
    run_probe(max_d=7)
