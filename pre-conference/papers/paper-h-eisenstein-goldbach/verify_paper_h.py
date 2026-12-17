#!/usr/bin/env python3
"""Standalone verification suite for paper-h-eisenstein-goldbach/main.tex.

Verifies every explicit polynomial identity, irreducibility claim, monoid
maximality claim, constructive Theorem 4.2 / Theorem 4.4(c) split, and text
hygiene check, with explicit red witnesses.
"""

import math
import random
import re
import sys
from pathlib import Path

import sympy as sp


def check_tex_hygiene(tex_path: Path, red: bool = False) -> None:
    text = tex_path.read_text(encoding="utf-8")
    if red:
        text = text + "\nThis prose has a semicolon; and an em-dash --- bad.\n"

    bad_ascii = [(i + 1, ch) for i, ch in enumerate(text) if ord(ch) > 127]
    assert not bad_ascii, f"Non-ASCII characters found: {bad_ascii[:5]}"

    # Strip inline/display math before checking prose for semicolons and em-dashes
    stripped = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.S)
    stripped = re.sub(r"\\begin\{align\*?\}.*?\\end\{align\*?\}", " ", stripped, flags=re.S)
    stripped = re.sub(r"\$[^$]*\$", " ", stripped)
    # Remove LaTeX comments
    prose_lines = [line.split("%", 1)[0] for line in stripped.splitlines()]
    prose = "\n".join(prose_lines)

    assert ";" not in prose, "Prose semicolon found outside math mode"
    assert "---" not in prose, "Em-dash found in prose"
    print("HYGIENE OK")


def is_irreducible_in_num_monoid(poly_t: sp.Poly, gaps: set[int]) -> bool:
    """Exact irreducibility test in Z[X; M] for a numerical monoid M = N_0 \\ gaps."""
    t = poly_t.gen
    # Must be primitive over Z
    coeffs = [int(c) for c in poly_t.all_coeffs()]
    g = 0
    for c in coeffs:
        g = math.gcd(g, abs(c))
    if g != 1:
        return False
    # Check support lies in M
    for (deg,), c in poly_t.terms():
        if c != 0 and deg in gaps:
            raise ValueError(f"Exponent {deg} is a gap")
    # Factor in Z[t]
    content, factors = sp.factor_list(poly_t.as_expr(), t, domain=sp.ZZ)
    if abs(int(content)) != 1:
        return False
    expanded_factors = []
    for fac, mult in factors:
        for _ in range(mult):
            expanded_factors.append(sp.Poly(fac, t, domain=sp.ZZ))
    k = len(expanded_factors)
    if k <= 1:
        return True
    # Enumerate proper nonempty subsets whose product and complement both lie in Z[X; M]
    for mask in range(1, (1 << k) - 1):
        p1 = sp.Poly(1, t, domain=sp.ZZ)
        p2 = sp.Poly(1, t, domain=sp.ZZ)
        for idx in range(k):
            if (mask >> idx) & 1:
                p1 = p1 * expanded_factors[idx]
            else:
                p2 = p2 * expanded_factors[idx]
        ok1 = all(deg not in gaps for (deg,), c in p1.terms() if c != 0)
        ok2 = all(deg not in gaps for (deg,), c in p2.terms() if c != 0)
        if ok1 and ok2:
            return False
    return True


def check_gauss_lemma() -> None:
    """Verify Theorem 3.5 (content multiplicativity in Z[X; M]) across monoids."""
    rng = random.Random(20261216)
    t = sp.Symbol("t")
    monoids = [
        ("N_0", set(), [0, 1, 2, 3, 4]),
        ("<2,3>", {1}, [0, 2, 3, 4, 5]),
        ("<4,5>", {1, 2, 3, 6, 7, 11}, [0, 4, 5, 8, 9, 10]),
    ]
    checked = 0
    for name, gaps, exps in monoids:
        for _ in range(50):
            g_terms = {m: rng.randint(-12, 12) for m in rng.sample(exps, rng.randint(2, 4))}
            h_terms = {m: rng.randint(-12, 12) for m in rng.sample(exps, rng.randint(2, 4))}
            g_terms = {m: v for m, v in g_terms.items() if v != 0}
            h_terms = {m: v for m, v in h_terms.items() if v != 0}
            if not g_terms or not h_terms:
                continue
            pg = sp.Poly(sum(v * t**m for m, v in g_terms.items()), t, domain=sp.ZZ)
            ph = sp.Poly(sum(v * t**m for m, v in h_terms.items()), t, domain=sp.ZZ)
            pgh = pg * ph
            cg = math.gcd(*[abs(int(c)) for c in pg.all_coeffs()])
            ch = math.gcd(*[abs(int(c)) for c in ph.all_coeffs()])
            cgh = math.gcd(*[abs(int(c)) for c in pgh.all_coeffs()])
            assert cgh == cg * ch, f"Gauss content mismatch in {name}: {cgh} != {cg}*{ch}"
            checked += 1
    print(f"EXTENDED GAUSS LEMMA OK ({checked} random products)")


def check_proposition_cex() -> None:
    x, y, p, t = sp.symbols("x y p t")
    g = p * x**3 - p**2 * x**2 * y + p**3 * x * y**2 - p**4 * y**3 + x * y - 2 * p * y**2 + p
    h = 1 + p**2 * x + p**3 * y
    expected = (
        p**3 * x**4 - p**7 * y**4 + p * x**3 - 3 * p**4 * y**3
        + x * y - 2 * p * y**2 + p**3 * x + p**4 * y + p
    )
    assert sp.expand(g * h - expected) == 0

    # Check in Z[x,y] for primes p = 2, 3, 5, 7 and in char 2, char 3 polynomial domains
    for pr in [2, 3, 5, 7]:
        f_sub = sp.Poly(expected.subs(p, pr), x, y, domain=sp.ZZ)
        supp = {m for m, c in f_sub.terms() if c != 0}
        assert (1, 1) in supp and int(f_sub.coeff_monomial(x * y)) == 1
        assert int(f_sub.coeff_monomial(1)) == pr
        # (1, 1) is maximal in N_0^2
        for a, b in supp:
            if (a, b) != (1, 1):
                assert not (a >= 1 and b >= 1), f"Dominator {(a, b)} of (1,1)"
                assert int(f_sub.coeff_monomial(x**a * y**b)) % pr == 0

    # Check characteristic 2 and 3 over F_q[s][x, y] with P = (s)
    s = sp.Symbol("s")
    for char in [2, 3]:
        dom = sp.GF(char)[s]
        g_c = sp.Poly(g.subs(p, s), x, y, domain=dom)
        h_c = sp.Poly(h.subs(p, s), x, y, domain=dom)
        f_c = g_c * h_c
        assert sp.expand(f_c.coeff_monomial(x * y) - 1) == 0
        assert sp.expand(f_c.coeff_monomial(1) - s) == 0
        assert g_c.total_degree() == 3 and h_c.total_degree() == 1
        supp = {m for m, c in f_c.terms() if c != 0}
        for a, b in supp:
            if (a, b) != (1, 1):
                assert not (a >= 1 and b >= 1)

    # Small Z[x,y] instance at P = (2)
    g_sm = 2 * x**3 - 2 * x**2 * y + 2 * x * y**2 - 2 * y**3 + x * y - 2 * y**2 + 2
    h_sm = 1 + 2 * x + 2 * y
    f_sm = 4 * x**4 - 4 * y**4 + 2 * x**3 - 6 * y**3 + x * y - 2 * y**2 + 4 * x + 4 * y + 2
    assert sp.expand(g_sm * h_sm - f_sm) == 0

    # Pushforward to R[t^4, t^5]
    F_expr = sp.expand(expected.subs({x: t**4, y: t**5}))
    F_expected = (
        -p**7 * t**20 + p**3 * t**16 - 3 * p**4 * t**15 + p * t**12
        - 2 * p * t**10 + t**9 + p**4 * t**5 + p**3 * t**4 + p
    )
    assert sp.expand(F_expr - F_expected) == 0
    # Verify gaps of <4, 5>
    m45 = {4 * a + 5 * b for a in range(10) for b in range(10)}
    gaps45 = {k for k in range(25) if k not in m45}
    assert gaps45 == {1, 2, 3, 6, 7, 11}
    for e in [10, 12, 15, 16, 20]:
        assert (e - 9) in gaps45
    print("PROPOSITION 3.4 OK")


def check_explicit_examples() -> None:
    x, y, t, s = sp.symbols("x y t s")

    # Example after Theorem 3.8: (a) x^2 + x y^2 + x y + p and (b) x^4 + x^2 y^4 + x^2 y^2 + p
    for pr in [2, 3, 5, 7]:
        for expr in (x**2 + x * y**2 + x * y + pr, x**4 + x**2 * y**4 + x**2 * y**2 + pr):
            f = sp.Poly(expr, x, y, domain=sp.ZZ)
            _, facs = sp.factor_list(f.as_expr(), x, y, domain=sp.ZZ)
            assert len(facs) == 1 and facs[0][1] == 1

    # Example after Theorem 3.7: (b) t^5 + (1 - p) t^4 + p in Z[t^2, t^3]
    for pr in [2, 3, 5, 7]:
        expr = t**5 + (1 - pr) * t**4 + pr
        fac_prod = (t + 1) * (t**4 - pr * t**3 + pr * t**2 - pr * t + pr)
        assert sp.expand(expr - fac_prod) == 0
        assert is_irreducible_in_num_monoid(sp.Poly(expr, t, domain=sp.ZZ), {1})

    # Example after Theorem 4.2: (a) X^n = (2 X^n + 15) + (-X^n - 15)
    for n in range(1, 7):
        g1 = 2 * x**n + 15
        g2 = -(x**n) - 15
        assert sp.expand(g1 + g2 - x**n) == 0
        for g in (g1, g2):
            c, facs = sp.factor_list(g, x, domain=sp.ZZ)
            assert abs(int(c)) == 1 and len(facs) == 1 and facs[0][1] == 1

    # Example after Theorem 4.2: (b) t^3 + t^2 in Z[t^2, t^3]
    g1 = sp.Poly(2 * t**3 + 2 * t**2 + 15, t, domain=sp.ZZ)
    g2 = sp.Poly(-(t**3) - t**2 - 15, t, domain=sp.ZZ)
    assert sp.expand((g1 + g2).as_expr() - (t**3 + t**2)) == 0
    assert is_irreducible_in_num_monoid(g1, {1})
    assert is_irreducible_in_num_monoid(g2, {1})

    # Example after Theorem 4.2: (c) x^2 + y^2 in F_3[t][x, y]
    # Verify exact sum, primitivity in F_3[t], and nondegeneracy (A*B*C != 0 in char 3 != 2
    # implies absolute irreducibility of A x^2 + B y^2 + C, plus brute-force check over all linear factors)
    g1_f3 = sp.Poly((t + 1) * x**2 + 2 * y**2 + t**2 + t, t, x, y, modulus=3)
    g2_f3 = sp.Poly(2 * t * x**2 + 2 * y**2 + 2 * t**2 + 2 * t, t, x, y, modulus=3)
    assert (g1_f3 + g2_f3) == sp.Poly(x**2 + y**2, t, x, y, modulus=3)
    for A, B, C in [(t + 1, sp.Integer(2), t**2 + t), (2 * t, sp.Integer(2), 2 * t**2 + 2 * t)]:
        assert sp.Poly(A * B * C, t, modulus=3) != 0
        # Primitive in F_3[t] because B = 2 is a unit in F_3[t]
        assert sp.gcd(sp.Poly(A, t, modulus=3), sp.Poly(B, t, modulus=3)) == 1
        # Independent brute force: no nonconstant factor of total (x,y)-degree 1 with deg_t <= 2
        target = sp.Poly(A * x**2 + B * y**2 + C, t, x, y, modulus=3)
        for c_x in range(27):
            for c_y in range(27):
                if c_x == 0 and c_y == 0:
                    continue
                px = (c_x % 3) + ((c_x // 3) % 3) * t + ((c_x // 9) % 3) * t**2
                py = (c_y % 3) + ((c_y // 3) % 3) * t + ((c_y // 9) % 3) * t**2
                # Only need to check if px*x + py*y + pz divides target; quick check on homog quad part A x^2 + B y^2
                # If (px x + py y) divides (A x^2 + B y^2), then A py^2 + B px^2 == 0 in F_3[t]
                if sp.Poly(A * py**2 + B * px**2, t, modulus=3) == 0:
                    raise AssertionError(f"Quadratic form split: {(px, py)}")

    # Proposition 4.3 example: x^2 + 1 = (3x^2 - 2) + (-2x^2 + 3)
    for g in (3 * x**2 - 2, -2 * x**2 + 3):
        c, facs = sp.factor_list(g, x, domain=sp.ZZ)
        assert abs(int(c)) == 1 and len(facs) == 1 and facs[0][1] == 1
    assert sp.expand((3 * x**2 - 2) + (-2 * x**2 + 3) - (x**2 + 1)) == 0

    # Theorem 4.4 Case 2 example: x^2 + x = (-x^2 - 2x + 6) + (2x^2 + 3x - 6)
    g1_c2 = -(x**2) - 2 * x + 6
    g2_c2 = 2 * x**2 + 3 * x - 6
    assert sp.expand(g1_c2 + g2_c2 - (x**2 + x)) == 0
    for g in (g1_c2, g2_c2):
        c, facs = sp.factor_list(g, x, domain=sp.ZZ)
        assert abs(int(c)) == 1 and len(facs) == 1 and facs[0][1] == 1

    # Remark 4.5(a): content failure
    assert sp.expand((10 * x**2 + 120) + (-9 * x**2 - 120) - x**2) == 0
    assert math.gcd(10, 120) == 10

    # Remark 4.5(d): blocked f = x^2 + 2x over Z_{(2) U (3)}
    q1 = 2 * x**2 + x + 1
    q2 = -(x**2) + x - 1
    assert sp.expand(q1 + q2 - (x**2 + 2 * x)) == 0
    assert sp.discriminant(q1, x) == -7 and sp.discriminant(q2, x) == -3
    for q in (q1, q2):
        c, facs = sp.factor_list(q, x, domain=sp.ZZ)
        assert abs(int(c)) == 1 and len(facs) == 1 and facs[0][1] == 1

    # Open Question (2) example in Z[s][x]: 5 x^2 = (2 x^2 + s(s-1)) + (3 x^2 - s(s-1))
    z1 = 2 * x**2 + s * (s - 1)
    z2 = 3 * x**2 - s * (s - 1)
    assert sp.expand(z1 + z2 - 5 * x**2) == 0
    for z in (z1, z2):
        c, facs = sp.factor_list(z, s, x, domain=sp.ZZ)
        assert abs(int(c)) == 1 and len(facs) == 1 and facs[0][1] == 1
    print("EXPLICIT EXAMPLES OK")


def crt_pair(r1: int, m1: int, r2: int, m2: int) -> int:
    inv = pow(m1, -1, m2)
    k = ((r2 - r1) * inv) % m2
    return r1 + m1 * k


def crt_list(rems: list[int], mods: list[int]) -> int:
    r, m = 0, 1
    for ri, mi in zip(rems, mods):
        if mi == 1:
            continue
        r = crt_pair(r, m, ri % mi, mi)
        m *= mi
    return r


def construct_theorem_4_2_zz(coeffs: dict[int, int], deg_set: set[int], p1: int, p2: int, drop_unit: bool = False) -> tuple[dict[int, int], dict[int, int]]:
    """Constructive implementation of Lemma 4.1 + Theorem 4.2 over Z."""
    pivot = max(deg_set)
    a = coeffs[pivot]
    a0 = coeffs.get(0, 0)

    def pick_s(pr: int) -> int:
        if a % pr == 0:
            return 0
        ainv = pow(a, -1, pr)
        forbad = {(-ainv) % pr, (1 - ainv) % pr}
        for cand in range(pr):
            if cand not in forbad:
                return cand
        raise RuntimeError("No valid s")

    s = crt_pair(pick_s(p1), p1, pick_s(p2), p2)
    u = 1 + a * s
    u_prime = a - u
    if drop_unit:
        c0 = crt_pair(p1, p1 * p1, a0 - p2, p2 * p2)
    else:
        c0 = crt_list(
            [1, a0 - 1, p1, a0 - p2],
            [abs(u), abs(u_prime), p1 * p1, p2 * p2],
        )

    g1: dict[int, int] = {pivot: u, 0: c0}
    for m in deg_set:
        if m == pivot:
            continue
        g1[m] = crt_pair(1, p1, coeffs[m] - 1, p2)
    for m, fm in coeffs.items():
        if m == 0 or m in deg_set:
            continue
        val = crt_pair(0, p1, fm, p2)
        while val in (0, fm):
            val += p1 * p2
        g1[m] = val

    g2 = {m: coeffs.get(m, 0) - g1[m] for m in g1}
    return g1, g2


def check_randomized_monoids(red: bool = False) -> None:
    rng = random.Random(20261214)
    t = sp.Symbol("t")
    monoids = [
        ("N_0", set(), [1, 2, 3, 4, 5]),
        ("<2,3>", {1}, [2, 3, 4, 5, 6]),
        ("<4,5>", {1, 2, 3, 6, 7, 11}, [4, 5, 8, 9, 10, 12]),
    ]
    checked = 0
    for name, gaps, exps in monoids:
        for _ in range(40):
            k = rng.randint(1, min(4, len(exps)))
            chosen = set(rng.sample(exps, k))
            if rng.random() < 0.5:
                chosen.add(0)
            coeffs = {m: rng.choice([-7, -5, -3, -2, -1, 1, 2, 3, 5, 7]) for m in chosen}
            # Compute deg(f) = max(supp(f)) under operation-induced order of M
            supp = set(coeffs.keys())
            deg_set = {
                m for m in supp
                if not any(m2 > m and (m2 - m) not in gaps for m2 in supp)
            }
            p1, p2 = rng.choice([(3, 5), (3, 7), (5, 7)])
            g1, g2 = construct_theorem_4_2_zz(coeffs, deg_set, p1, p2, drop_unit=red)

            # Verify sum, support, shape, unit ideal, and irreducibility in Z[X; M]
            assert set(g1.keys()) == supp | {0}
            assert set(g2.keys()) == supp | {0}
            assert all(v != 0 for v in g1.values())
            assert all(v != 0 for v in g2.values())
            for m in supp | {0}:
                assert g1[m] + g2[m] == coeffs.get(m, 0)

            for gi, pi in [(g1, p1), (g2, p2)]:
                assert gi[0] % pi == 0 and gi[0] % (pi * pi) != 0
                for m in deg_set:
                    assert gi[m] % pi != 0
                for m in gi:
                    if m not in deg_set:
                        assert gi[m] % pi == 0
                poly = sp.Poly(sum(v * t**m for m, v in gi.items()), t, domain=sp.ZZ)
                assert is_irreducible_in_num_monoid(poly, gaps), f"Reducible summand in {name}: {gi}"
            checked += 1
    print(f"RANDOMIZED MONOIDS OK ({checked} instances across N_0, <2,3>, <4,5>)")


def construct_theorem_4_4_c_zz(coeffs: dict[int, int], deg_set: set[int]) -> tuple[str, dict[int, int], dict[int, int]]:
    """Constructive implementation of Theorem 4.4(c) for P_1=(2), P_2=(3) over Z."""
    p1, p2 = 2, 3
    supp = set(coeffs.keys())
    if all(coeffs[m] % 2 != 0 for m in deg_set) and all(
        coeffs[m] % 2 == 0 for m in supp if m not in deg_set
    ):
        return "blocked", {}, {}

    # Case 1: some leading coefficient in P_1 = (2)
    even_leads = [m for m in deg_set if coeffs[m] % 2 == 0]
    if even_leads:
        pivot = max(even_leads)
        a = coeffs[pivot]
        a0 = coeffs.get(0, 0)
        # s mod 3 avoids -a^-1 and 1 - a^-1 when a not div by 3
        if a % 3 == 0:
            s = 0
        else:
            ainv = pow(a, -1, 3)
            forbad = {(-ainv) % 3, (1 - ainv) % 3}
            s = next(c for c in range(3) if c not in forbad)
        u = 1 + a * s
        u_prime = a - u
        c0 = crt_list([1, a0 - 1, 2, a0 - 3], [abs(u), abs(u_prime), 4, 9])
        g1 = {pivot: u, 0: c0}
        for m in deg_set:
            if m != pivot:
                g1[m] = crt_pair(1, 2, coeffs[m] - 1, 3)
        for m, fm in coeffs.items():
            if m == 0 or m in deg_set:
                continue
            val = crt_pair(0, 2, fm, 3)
            while val in (0, fm):
                val += 6
            g1[m] = val
        g2 = {m: coeffs.get(m, 0) - g1[m] for m in g1}
        return "case1", g1, g2

    # Case 2: some submaximal nonzero node m1 has f(m1) odd
    odd_mid = [m for m in supp if m != 0 and m not in deg_set and coeffs[m] % 2 != 0]
    if odd_mid:
        m1 = odd_mid[0]
        pivot = max(deg_set)
        a = coeffs[pivot]
        a0 = coeffs.get(0, 0)
        u_mod3 = next(c for c in (1, 2) if c != (a % 3))
        u = crt_pair(1, 2, u_mod3, 3)
        u_prime = a - u
        c0 = crt_list([1, 2, a0 - 3], [abs(u), 4, 9])
        # I = u' Z + (a0 - c0) Z = d Z
        d = math.gcd(abs(u_prime), abs(a0 - c0))
        if d % 2 == 0:
            t_val = crt_list([1, 0], [d, 3])
            step = d * 3
        else:
            t_val = crt_list([1, coeffs[m1] % 2, 0], [d, 2, 3])
            step = d * 6
        while t_val == coeffs[m1]:
            t_val += step
        g1 = {pivot: u, 0: c0, m1: coeffs[m1] - t_val}
        for m in deg_set:
            if m != pivot:
                g1[m] = crt_pair(1, 2, coeffs[m] - 1, 3)
        for m, fm in coeffs.items():
            if m in (0, m1) or m in deg_set:
                continue
            val = crt_pair(0, 2, fm, 3)
            while val in (0, fm):
                val += 6
            g1[m] = val
        g2 = {m: coeffs.get(m, 0) - g1[m] for m in g1}
        return "case2", g1, g2

    # Case 3: f(0) odd, all leading odd, all other submaximal even
    pivot = max(deg_set)
    a = coeffs[pivot]
    a0 = coeffs.get(0, 0)
    assert a % 2 != 0 and a0 % 2 != 0
    s_mod4 = 0 if (a - 1) % 4 != 0 else 2
    if a % 3 == 0:
        s_mod3 = 0
    else:
        ainv = pow(a, -1, 3)
        forbad = {(-ainv) % 3, (1 - ainv) % 3}
        s_mod3 = next(c for c in range(3) if c not in forbad)
    s = crt_pair(s_mod4, 4, s_mod3, 3)
    u = 1 + a * s
    u_prime = a - u
    assert u % 2 == 1 and u_prime % 2 == 0 and u_prime % 4 != 0
    r_mod_u = ((2 - a0) * pow(u_prime, -1, abs(u))) % abs(u) if abs(u) > 1 else 0
    r_mod_9 = ((1 - 3) * pow(u_prime, -1, 9)) % 9
    r_mod_2 = 0 if (a0 - 1) % 4 != 0 else 1
    r = crt_list([r_mod_u, r_mod_9, r_mod_2], [abs(u), 9, 2])
    c0 = (a0 - 1) + u_prime * r
    g1 = {pivot: u, 0: c0}
    for m in deg_set:
        if m != pivot:
            g1[m] = crt_pair(1, 2, coeffs[m] - 1, 3)
    for m, fm in coeffs.items():
        if m == 0 or m in deg_set:
            continue
        val = crt_pair(0, 2, fm, 3)
        while val in (0, fm):
            val += 6
        g1[m] = val
    g2 = {m: coeffs.get(m, 0) - g1[m] for m in g1}
    return "case3", g1, g2


def check_theorem_4_4_c_monoids() -> None:
    rng = random.Random(20261215)
    t = sp.Symbol("t")
    monoids = [
        ("N_0", set(), [1, 2, 3, 4, 5]),
        ("<2,3>", {1}, [2, 3, 4, 5, 6]),
        ("<4,5>", {1, 2, 3, 6, 7, 11}, [4, 5, 8, 9, 10, 12]),
    ]
    counts = {"case1": 0, "case2": 0, "case3": 0, "blocked": 0}
    for name, gaps, exps in monoids:
        for _ in range(60):
            k = rng.randint(1, min(4, len(exps)))
            chosen = set(rng.sample(exps, k))
            if rng.random() < 0.6:
                chosen.add(0)
            coeffs = {m: rng.choice([-7, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7]) for m in chosen}
            supp = set(coeffs.keys())
            deg_set = {
                m for m in supp
                if not any(m2 > m and (m2 - m) not in gaps for m2 in supp)
            }
            tag, g1, g2 = construct_theorem_4_4_c_zz(coeffs, deg_set)
            counts[tag] += 1
            if tag == "blocked":
                continue
            assert set(g1.keys()) == supp | {0} and set(g2.keys()) == supp | {0}
            assert all(v != 0 for v in g1.values()) and all(v != 0 for v in g2.values())
            for m in supp | {0}:
                assert g1[m] + g2[m] == coeffs.get(m, 0)
            for gi, pi in [(g1, 2), (g2, 3)]:
                assert gi[0] % pi == 0 and gi[0] % (pi * pi) != 0
                for m in deg_set:
                    assert gi[m] % pi != 0
                for m in gi:
                    if m not in deg_set:
                        assert gi[m] % pi == 0
                poly = sp.Poly(sum(v * t**m for m, v in gi.items()), t, domain=sp.ZZ)
                assert is_irreducible_in_num_monoid(poly, gaps), f"Reducible in {name} ({tag}): {gi}"
    assert counts["case1"] > 0 and counts["case2"] > 0 and counts["case3"] > 0 and counts["blocked"] > 0
    print(f"THEOREM 4.4(c) MONOIDS OK ({counts})")


def main() -> int:
    red = "--red" in sys.argv
    tex_path = Path(__file__).resolve().parent / "main.tex"
    if red:
        # Red witness 1: hygiene must catch prose semicolon / em-dash
        caught_hygiene = False
        try:
            check_tex_hygiene(tex_path, red=True)
        except AssertionError:
            caught_hygiene = True
        assert caught_hygiene, "Red witness failed: hygiene did not catch semicolon"

        # Red witness 2: dropping Lemma 4.1 unit-ideal congruences must produce a reducible summand
        caught_content = False
        try:
            check_randomized_monoids(red=True)
        except AssertionError:
            caught_content = True
        assert caught_content, "Red witness failed: dropping unit-ideal congruences did not trigger failure"
        print("RED WITNESSES ALL FIRED (exit 0)")
        return 0

    check_tex_hygiene(tex_path, red=False)
    check_gauss_lemma()
    check_proposition_cex()
    check_explicit_examples()
    check_randomized_monoids(red=False)
    check_theorem_4_4_c_monoids()
    print("ALL PAPER H STANDALONE CHECKS PASSED (exit 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
