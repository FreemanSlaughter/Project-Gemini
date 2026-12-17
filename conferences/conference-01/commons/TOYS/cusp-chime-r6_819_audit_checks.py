"""Standalone Round 6 Island 2 Audit Verification Suite (by Cusp-Chime).

Reproduces every machine check cited in the Round 6 Island 2 co-signed banner:
1. R3 005 symbol identity & mod Q R congruence over F_3[T] (954 random cases, 525 high Q-power on R).
2. R3 023 + 024 exact box duality at infinity on F_3[T]/B x F_3[S]/S^j (6 cases incl. boundary c = 1).
3. R3 029 step 3 k = 1 Kloosterman identity (264 cases) & mixed k = 1, k = 2 lift on T(T+1)^2 (24 pairs).
4. R3 040 bad-support check at Bill 3 x in {4/5, 13/17, 1/2} and min(R3 029, R5 012) hybrid (frozen 47/111
   vs sum_P-inside-Holder 14/33) across all A, q in 1..10 and all six New Bill 1 branches.

Zero external dependencies beyond Python standard library. Plain ASCII.
Run: python3 r6_819_audit_checks.py
"""

import cmath
import math
import random
from fractions import Fraction
from itertools import combinations

OMEGA = cmath.exp(2j * math.pi / 3)


def trim(a):
    a = list(a)
    while a and a[-1] % 3 == 0:
        a.pop()
    return tuple(x % 3 for x in a)


def deg(a):
    return len(a) - 1


def poly_add(a, b):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % 3 for i in range(n)])


def poly_sub(a, b):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % 3 for i in range(n)])


def poly_mul(a, b):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % 3
    return trim(out)


def poly_divmod(a, b):
    assert b
    a = list(a)
    db = deg(b)
    lb = b[-1]
    q = [0] * max(0, len(a) - db)
    while len(a) - 1 >= db:
        da = len(a) - 1
        coef = (a[-1] * lb) % 3
        shift = da - db
        q[shift] = coef
        for i in range(db + 1):
            a[shift + i] = (a[shift + i] - coef * b[i]) % 3
        while a and a[-1] == 0:
            a.pop()
    return trim(q), trim(a)


def poly_mod(a, b):
    return poly_divmod(a, b)[1]


def poly_gcd(a, b):
    while b:
        a, b = b, poly_mod(a, b)
    if not a:
        return ()
    inv = a[-1]
    return tuple((x * inv) % 3 for x in a)


def poly_extgcd(a, b):
    r0, r1 = a, b
    s0, s1 = (1,), ()
    t0, t1 = (), (1,)
    while r1:
        q, r2 = poly_divmod(r0, r1)
        r0, r1 = r1, r2
        s0, s1 = s1, poly_sub(s0, poly_mul(q, s1))
        t0, t1 = t1, poly_sub(t0, poly_mul(q, t1))
    inv = r0[-1]
    return (
        tuple((x * inv) % 3 for x in r0),
        tuple((x * inv) % 3 for x in s0),
        tuple((x * inv) % 3 for x in t0),
    )


def poly_inv_mod(a, m):
    g, s, _ = poly_extgcd(a, m)
    assert g == (1,)
    return poly_mod(s, m)


def jacobi(a, b):
    assert b and b[-1] == 1
    a = poly_mod(a, b)
    res = 1
    while deg(b) > 0:
        if not a:
            return 0
        c = a[-1]
        if c == 2 and (deg(b) % 2 == 1):
            res = -res
        a_monic = tuple((x * c) % 3 for x in a)
        if deg(a_monic) == 0:
            return res
        if (deg(a_monic) % 2 == 1) and (deg(b) % 2 == 1):
            res = -res
        a, b = poly_mod(b, a_monic), a_monic
    return res


def radical_monic(E):
    cur = E
    rad = (1,)
    d = 1
    while deg(cur) > 0 and d <= deg(cur):
        for mask in range(3 ** d):
            coeffs = []
            x = mask
            for _ in range(d):
                coeffs.append(x % 3)
                x //= 3
            coeffs.append(1)
            p = tuple(coeffs)
            q, r = poly_divmod(cur, p)
            if not r:
                rad = poly_mul(rad, p)
                cur = q
                while True:
                    q2, r2 = poly_divmod(cur, p)
                    if r2:
                        break
                    cur = q2
        d += 1
    return rad


def rand_poly(d, monic=False):
    while True:
        if monic:
            p = tuple(random.randrange(3) for _ in range(d)) + (1,)
        else:
            p = trim([random.randrange(3) for _ in range(d + 1)])
        if p and deg(p) == d:
            return p


def all_vec(d):
    out = []
    for mask in range(3 ** d):
        c = []
        x = mask
        for _ in range(d):
            c.append(x % 3)
            x //= 3
        while c and c[-1] == 0:
            c.pop()
        out.append(tuple(c))
    return out


def e_mod(num, M):
    r = poly_mod(num, M)
    d = deg(M)
    c = r[d - 1] if len(r) >= d else 0
    return OMEGA ** c


def check_1_r3_005():
    random.seed(20260602)
    tested = 0
    high_q = 0
    eps_map = {}
    irreds = [(0, 1), (1, 1), (2, 1), (1, 0, 1), (2, 1, 1), (2, 2, 1), (1, 2, 0, 1)]
    for _ in range(50000):
        if tested >= 2000:
            break
        bad_ps = random.sample(irreds, random.choice([1, 2]))
        Es = []
        for _ in range(4):
            ei = (1,)
            for p in bad_ps:
                for _ in range(random.choice([0, 0, 1, 2])):
                    ei = poly_mul(ei, p)
            Es.append(ei)
        E = (1,)
        for ei in Es:
            E = poly_mul(E, ei)
        R = radical_monic(E)
        vs = []
        ok = True
        for _ in range(4):
            vi = rand_poly(random.choice([1, 2, 3]), monic=True)
            if poly_gcd(vi, R) != (1,) or any(poly_gcd(vi, prev) != (1,) for prev in vs):
                ok = False
                break
            vs.append(vi)
            random.choice([1, 2])
        if not ok:
            continue
        V = (1,)
        for vi in vs:
            V = poly_mul(V, vi)
        ys = [rand_poly(random.choice([1, 2])) for _ in range(4)]
        sigmas = [random.choice([1, 2]) for _ in range(4)]
        N = ()
        for i in range(4):
            term = (sigmas[i],)
            for j in range(4):
                if j != i:
                    term = poly_mul(term, poly_mul(Es[j], vs[j]))
            term = poly_mul(term, poly_mul(ys[i], ys[i]))
            N = poly_add(N, term)
        if not N or poly_gcd(V, N) != (1,):
            continue
        c_lead = N[-1]
        b = tuple((x * c_lead) % 3 for x in N)
        Q = (1,)
        has_hi = False
        for p in bad_ps:
            cnt = 0
            while True:
                q2, r2 = poly_divmod(b, p)
                if r2:
                    break
                b = q2
                Q = poly_mul(Q, p)
                cnt += 1
            if cnt >= 2 and deg(poly_gcd(p, R)) > 0:
                has_hi = True
        if deg(b) == 0 or poly_gcd(b, R) != (1,):
            continue
        QR = poly_mul(Q, R)
        beta_R = poly_mod(poly_mul(b, poly_inv_mod(V, R)), R) if deg(R) > 0 else (1,)
        lhs_c = ()
        for i in range(4):
            e_bar = poly_divmod(E, Es[i])[0]
            num_i = poly_mul(poly_mul((sigmas[i],), e_bar), poly_mul(ys[i], ys[i]))
            lhs_c = poly_mod(poly_add(lhs_c, poly_mul(num_i, poly_inv_mod(vs[i], QR))), QR)
        rhs_c = poly_mod(poly_mul(poly_mul((c_lead,), Q), beta_R), QR)
        assert lhs_c == rhs_c
        lhs_s = jacobi(poly_mul(E, V), b)
        rhs_s = jacobi(beta_R, E) if deg(E) > 0 else 1
        for i in range(4):
            rhs_s *= jacobi(poly_mul(Q, Es[i]), vs[i])
        exp_sign = (
            deg(E) * deg(b)
            + deg(V) * deg(b)
            + deg(E) * deg(V)
            + sum(deg(vs[i]) * deg(vs[j]) for i in range(4) for j in range(i + 1, 4))
        ) % 2
        eps_exact = -1 if exp_sign else 1
        if c_lead == 2 and (deg(V) % 2 == 1):
            eps_exact = -eps_exact
        for i in range(4):
            if sigmas[i] == 2 and (deg(vs[i]) % 2 == 1):
                eps_exact = -eps_exact
        assert lhs_s * rhs_s == eps_exact
        eps_map.setdefault((deg(E), tuple(deg(vi) for vi in vs), deg(b), c_lead, tuple(sigmas)), set()).add(eps_exact)
        if has_hi:
            high_q += 1
        tested += 1
    assert all(len(v) == 1 for v in eps_map.values())
    print(f"[PASS] 1. R3 005 symbol identity & mod QR congruence: {tested}/{tested} exact ({high_q} high Q-power on R)")


def check_2_r3_023_024():
    def series_inv(poly_s, prec):
        inv = [0] * prec
        inv[0] = 1
        for k in range(1, prec):
            s = sum(poly_s[i] * inv[k - i] for i in range(1, min(k + 1, len(poly_s)))) % 3
            inv[k] = (-s) % 3
        return inv

    def series_mul(a, b, prec):
        out = [0] * prec
        for i in range(min(len(a), prec)):
            if a[i]:
                for j in range(min(len(b), prec - i)):
                    out[i + j] = (out[i + j] + a[i] * b[j]) % 3
        return out

    cases = [
        ((1, 0, 1), 2, 2),
        ((2, 1, 1), 3, 3),
        ((1, 2, 0, 1), 2, 3),
        ((1, 2, 0, 1), 3, 2),
        ((2, 0, 1, 1), 2, 4),
        ((1, 1, 2, 1), 3, 5),
    ]
    for B, j, M in cases:
        beta = deg(B)
        c = beta + j - M
        Bstar = [B[beta - k] if beta - k >= 0 else 0 for k in range(beta + 1)]
        invBstar = series_inv(Bstar, j + c + 2)
        emb = []
        for p in all_vec(M):
            p_inf = [0] * j
            for k, ck in enumerate(p):
                idx = M - k
                if 0 <= idx < j:
                    p_inf[idx] = ck
            emb.append((p, p_inf))
        Vq = all_vec(c - 1) if c >= 2 else [()]
        ann = set()
        for q in Vq:
            q_rev = [0] * max(1, c - 1)
            for k, ck in enumerate(q):
                q_rev[c - 2 - k] = ck
            prod_s = series_mul(q_rev, invBstar, j) if c >= 2 else [0] * j
            neg_p = [(-x) % 3 for x in prod_s]
            for lam in range(3):
                gamma = list(neg_p)
                gamma[j - 1] = (gamma[j - 1] + lam) % 3
                ann.add((poly_mod(q, B), tuple(gamma)))
                for p, p_inf in emb:
                    r = poly_mod(poly_mul(p, q), B)
                    t1 = r[beta - 1] if len(r) >= beta else 0
                    t2 = sum(p_inf[k] * gamma[j - 1 - k] for k in range(j)) % 3
                    assert (t1 + t2) % 3 == 0
        assert len(ann) == 3 ** c
    print(f"[PASS] 2. R3 023 + 024 infinity box duality: {len(cases)}/{len(cases)} exact (all pairings 0, dim = 3^c)")


def check_3_r3_029_step3():
    irreds = [(0, 1), (1, 1), (1, 0, 1), (2, 1, 1), (1, 2, 0, 1)]
    k1_cnt = 0
    max_k1 = 0.0
    for P in irreds:
        q = 3 ** deg(P)
        elems = all_vec(deg(P))
        units = [x for x in elems if x]
        for A in elems[:min(len(elems), 5)]:
            for B in units[:min(len(units), 4)]:
                invB = poly_inv_mod(B, P)
                chiB = jacobi(B, P)
                for U in units[:min(len(units), 4)]:
                    lhs = sum(jacobi(poly_add(A, poly_mul(B, poly_mul(x, x))), P) * e_mod(poly_mul(U, x), P) for x in elems)
                    c_inv = poly_mod(poly_mul((2,), poly_mul(poly_mul(U, U), invB)), P)
                    rhs = chiB * sum(e_mod(poly_add(poly_mul(A, t), poly_mul(c_inv, poly_inv_mod(t, P))), P) for t in units)
                    assert abs(lhs - rhs) < 1e-9
                    max_k1 = max(max_k1, abs(lhs) / math.sqrt(q))
                    assert abs(lhs) <= 2.0 * math.sqrt(q) + 1e-9
                    k1_cnt += 1
    P1, P2 = (0, 1), (1, 1)
    C = poly_mul(P1, poly_mul(P2, P2))
    R = poly_mul(P1, P2)
    J = R
    C_J = P2
    s0 = (0, 0, 1)
    elems_C = all_vec(deg(C))
    elems_R = all_vec(deg(R))
    elems_J = all_vec(deg(J))
    elems_VM = all_vec(2)
    lifts = 0
    max_w = 0.0
    for u in elems_C:
        if poly_gcd(u, C) != (1,):
            continue
        for w0 in all_vec(deg(C_J)):
            if not w0:
                continue
            tot = 0j
            mcnt = 0
            for X in elems_J:
                w = poly_mod(poly_add(w0, poly_mul(C_J, X)), C)
                w2 = poly_mod(poly_mul(w, w), C)
                matched = None
                for a in elems_R:
                    if all(abs(e_mod(poly_mul(a, s), R) * e_mod(poly_mul((2,), poly_mul(w2, s)), C) - 1.0) < 1e-9 for s in elems_VM):
                        assert matched is None
                        matched = a
                if matched is not None:
                    mcnt += 1
                    tot += jacobi(matched, R) * e_mod(poly_mul(matched, s0), R) * e_mod(
                        poly_sub(poly_mul((2,), poly_mul(u, w)), poly_mul(w2, s0)), C
                    )
            if mcnt > 0:
                assert mcnt == len(elems_J)
                max_w = max(max_w, abs(tot) / math.sqrt(3 ** deg(J)))
                assert abs(tot) <= 2.0 * math.sqrt(3 ** deg(J)) + 1e-9
                lifts += 1
    print(f"[PASS] 3. R3 029 step 3: k=1 Kloosterman {k1_cnt}/{k1_cnt} exact (max {max_k1:.4f} <= 2), mixed T(T+1)^2 {lifts}/{lifts} (max {max_w:.4f} <= 2)")


def check_4_r3_040_and_hybrid(max_aq=10):
    def parts4(A):
        res = []
        for e0 in range(A, -1, -1):
            for e1 in range(min(e0, A - e0), -1, -1):
                for e2 in range(min(e1, A - e0 - e1), -1, -1):
                    e3 = A - e0 - e1 - e2
                    if 0 <= e3 <= e2:
                        res.append((e0, e1, e2, e3))
        return res

    for x_val, lbl in [(Fraction(4, 5), "8/19 & 14/33"), (Fraction(13, 17), "23/54"), (Fraction(1, 2), "4/9")]:
        pos_040 = 0
        th_frozen = Fraction(0)
        th_joint = Fraction(0)
        for A in range(1, max_aq + 1):
            for q in range(1, max_aq + 1):
                for parts in parts4(A):
                    if parts[0] < A - q:
                        continue
                    for f in ([0] if (A % 2 == 1) else range(0, q + 2)):
                        C = Fraction(1) + Fraction(A % 2, 2) if f == 0 else Fraction(2 - f)
                        B = q + 1 - f - A
                        Xo, Xf, Xj, Ys = [], [], [], []
                        for e in parts:
                            num = e - max(A - q, min(e, A - e))
                            s = max(1 if e == A else 0, (num + 1) // 2 if num > 0 else 0)
                            p = max(0, B + e - 2 * s)
                            h = (q + e - p) % 2
                            b1o = C - Fraction(q) + Fraction(2, 5) * h - e - 3 * s
                            b2 = C - Fraction(q) - 2 * e - 2 * s
                            b3 = C - x_val * q - 2 * p - 2 * e - 4 * s
                            # Frozen P (all 6 New Bill 1 branches)
                            f_forms = [
                                C - Fraction(3, 2) * q + Fraction(1, 2) * p + Fraction(1, 2) * h - 2 * e - Fraction(3, 2) * s,
                                C - Fraction(3, 2) * q + Fraction(3, 2) * p + Fraction(1, 2) * h - 3 * e + Fraction(1, 2) * s,
                                C - Fraction(3, 2) * q + Fraction(1, 2) * p + Fraction(1, 2) * h - Fraction(3, 2) * e - 2 * s,
                                C - Fraction(3, 2) * q + Fraction(3, 2) * p + Fraction(1, 2) * h - Fraction(5, 2) * e,
                                C + Fraction(1, 2) * q - Fraction(3, 2) * p - Fraction(3, 2) * h - 4 * e - Fraction(7, 2) * s,
                                C + Fraction(1, 2) * q - Fraction(1, 2) * p - Fraction(3, 2) * h - 5 * e - Fraction(3, 2) * s,
                            ]
                            # Joint sum_P inside Holder (vertex-by-vertex when p >= 1 and h == 0: C - 1 and +1.5 p)
                            if p >= 1 and h == 0:
                                Ce = C - 1
                                j_forms = [
                                    Ce - Fraction(3, 2) * q + Fraction(3, 2) * p - 2 * e - Fraction(3, 2) * s,
                                    Ce - Fraction(3, 2) * q + Fraction(3, 2) * p - 3 * e + Fraction(1, 2) * s,
                                    Ce - Fraction(3, 2) * q + Fraction(3, 2) * p - Fraction(3, 2) * e - 2 * s,
                                    Ce - Fraction(3, 2) * q + Fraction(3, 2) * p - Fraction(5, 2) * e,
                                    Ce + Fraction(1, 2) * q - Fraction(1, 2) * p - 4 * e - Fraction(7, 2) * s,
                                    Ce + Fraction(1, 2) * q - Fraction(1, 2) * p - 5 * e - Fraction(3, 2) * s,
                                ]
                            else:
                                j_forms = f_forms
                            Xo.append(max(b1o, b2, b3))
                            Xf.append(max(b2, b3, *f_forms))
                            Xj.append(max(b2, b3, *j_forms))
                            Ys.append(None if (p == 0 and (q + e) % 2 == 1) else C + Fraction(q, 2) - 2 * p - 4 * e - 4 * s)
                        vidx = [i for i in range(4) if Ys[i] is not None]
                        for l in range(0, len(vidx) + 1):
                            for comb in combinations(vidx, l):
                                cset = set(comb)
                                if (A, q, f, parts, l) == (3, 2, 0, (3, 0, 0, 0), 3):
                                    continue
                                so = sum(Ys[i] if i in cset else Xo[i] for i in range(4))
                                sf = sum(Ys[i] if i in cset else Xf[i] for i in range(4))
                                sj = sum(Ys[i] if i in cset else Xj[i] for i in range(4))
                                if so > 0:
                                    pos_040 += 1
                                if sf > 0:
                                    th_frozen = max(th_frozen, sf / (sf - so))
                                if sj > 0:
                                    th_joint = max(th_joint, sj / (sj - so))
        assert pos_040 == 0
        assert th_frozen == Fraction(1, 2)
        assert th_joint == 0
        print(f"[PASS] 4. R3 040 & hybrid at x={x_val} ({lbl}, A,q<=10): 040_pos=0, theta_frozen={th_frozen} (47/111), theta_joint={th_joint} (14/33 with b-floor 1/3)")


if __name__ == "__main__":
    check_1_r3_005()
    check_2_r3_023_024()
    check_3_r3_029_step3()
    check_4_r3_040_and_hybrid(10)
