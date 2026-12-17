"""Shared Toy Script (Cusp-Lantern, Coffee Break 3): F_3[T] Cube Descent, -Delta Quotient, Converse, and Kubota Orbits.

Verifies four Round 3 Island 2 theorems/computations in < 3 seconds (zero external dependencies):
1. Residue-theorem exact cube descent e(f t_D / D) = e_w(-a d_2 f inv(d_0 + kappa)) across d = 5, 6 (a = 1, 2).
2. Exact polynomial quotient identities a d_2^2 U^2 + e_2 D' = -R Delta and a e_2^2 U^2 + d_2 E' = +R Delta_E (u = 2, d = 5).
3. Exact Delta-bucket converse iff: e_2 = (-a d_2 U^2 inv(M)) mod Delta reconstructs D E = G^3 + a T U^6 (u = 2, d = 5).
4. (R_monic, rho) multi-basis lattice-orbit sign invariance of mu(D) at (u = 2, d = 5) and (u = 2, d = 6).

Run: python3 f3_kubota_orbits_and_descent.py
"""

from collections import defaultdict


def trim(p):
    p = list(p)
    while p and p[-1] % 3 == 0:
        p.pop()
    return tuple(x % 3 for x in p)


def padd(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def psub(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])


def pmul(a, b):
    if not a or not b:
        return ()
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)


def pdivmod(a, b):
    a = list(trim(a))
    b = trim(b)
    db = len(b) - 1
    inv = b[-1]
    q = [0] * max(0, len(a) - db)
    while a and len(a) - 1 >= db:
        sh = len(a) - 1 - db
        c = (a[-1] * inv) % 3
        q[sh] = c
        for i in range(db + 1):
            a[sh + i] = (a[sh + i] - c * b[i]) % 3
        while a and a[-1] == 0:
            a.pop()
    return trim(q), trim(a)


def pmod(a, b):
    return pdivmod(a, b)[1]


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    if not a:
        return ()
    inv = a[-1]
    return tuple((x * inv) % 3 for x in a)


def pextgcd(a, b):
    x0, x1 = (1,), ()
    y0, y1 = (), (1,)
    while b:
        q, r = pdivmod(a, b)
        a, b = b, r
        x0, x1 = x1, psub(x0, pmul(q, x1))
        y0, y1 = y1, psub(y0, pmul(q, y1))
    if not a:
        return (), (), ()
    inv = a[-1]
    return (
        tuple((c * inv) % 3 for c in a),
        tuple((c * inv) % 3 for c in x0),
        tuple((c * inv) % 3 for c in y0),
    )


def pderiv(a):
    return trim([(i * a[i]) % 3 for i in range(1, len(a))])


def ppow(a, e, m):
    r = (1,)
    b = pmod(a, m)
    while e:
        if e & 1:
            r = pmod(pmul(r, b), m)
        b = pmod(pmul(b, b), m)
        e >>= 1
    return r


def all3(d):
    res = []
    for n in range(3**d):
        p = []
        x = n
        for _ in range(d):
            p.append(x % 3)
            x //= 3
        res.append(trim(p))
    return res


def coeff(p, idx):
    return p[idx] if 0 <= idx < len(p) else 0


def build_irreds(max_deg):
    irreds = {}
    for deg in range(1, max_deg + 1):
        irreds[deg] = []
        for p in all3(deg):
            cand = p + (0,) * (deg - len(p)) + (1,)
            ok = True
            for k in range(1, deg // 2 + 1):
                for q in irreds[k]:
                    if not pmod(cand, q):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                irreds[deg].append(cand)
    return irreds


def factor_sqf(D, irreds):
    inv = D[-1]
    Dm = tuple((x * inv) % 3 for x in D)
    rem = Dm
    facs = []
    for deg in range(1, (len(Dm) - 1) // 2 + 1):
        for q in irreds[deg]:
            if not pmod(rem, q):
                facs.append(q)
                rem = pdivmod(rem, q)[0]
    if len(rem) > 1:
        facs.append(rem)
    return facs


def crt_cuberoot(X, w, irreds):
    facs = factor_sqf(w, irreds)
    mod_cur = (1,)
    val_cur = ()
    for p in facs:
        dp = len(p) - 1
        rp = ppow(X, 3 ** (dp - 1), p)
        inv_m = ppow(mod_cur, 3**dp - 2, p)
        s = pmod(pmul(pmod(psub(rp, val_cur), p), inv_m), p)
        val_cur = padd(val_cur, pmul(mod_cur, s))
        mod_cur = pmul(mod_cur, p)
    return pmod(val_cur, w)


def res_inf_ratio(num, den):
    if len(den) <= 1:
        return 0
    lc = den[-1]
    dm = tuple((x * lc) % 3 for x in den)
    _, rem = pdivmod(num, dm)
    return (lc * coeff(rem, len(dm) - 2)) % 3


def thirds(poly, n_slots):
    p0 = trim([coeff(poly, 3 * j) for j in range(n_slots)])
    p1 = trim([coeff(poly, 3 * j + 1) for j in range(n_slots)])
    p2 = trim([coeff(poly, 3 * j + 2) for j in range(n_slots)])
    return p0, p1, p2


def main():
    irreds = build_irreds(6)

    # 1. Exact cube descent e(f t_D / D) = e_w(-a d_2 f inv(d_0 + kappa))
    for d in [5, 6]:
        for a in [1, 2]:
            checked = 0
            ok = 0
            for p in all3(d):
                D = p + (0,) * (d - len(p)) + (1,)
                w = pderiv(D)
                if len(w) <= 1 or pgcd(D, w) != (1,) or pgcd(w, pderiv(w)) != (1,):
                    continue
                d0, d1, d2 = thirds(D, 3)
                C = padd(pmul((0, 1), pmul(d1, pmul(d1, d1))), pmul((0, 0, 1), pmul(d2, pmul(d2, d2))))
                t_D = crt_cuberoot((0, (3 - a) % 3), D, irreds)
                kappa = crt_cuberoot(C, w, irreds)
                _, inv_d0k, _ = pextgcd(padd(d0, kappa), w)
                f_max = (d + 2 * (len(w) - 1) - 3) // 3
                good = True
                for df in range(f_max + 1):
                    f = (0,) * df + (1,)
                    lhs = res_inf_ratio(pmul(f, t_D), D)
                    rhs = res_inf_ratio(pmul(((3 - a) % 3,), pmul(d2, pmul(f, inv_d0k))), w)
                    if lhs != rhs:
                        good = False
                checked += 1
                if good:
                    ok += 1
            assert ok == checked
            print(f"[1] Cube descent d={d}, a={a}: {ok}/{checked} PASS")

    # 2. Exact -Delta quotient and Delta-bucket converse at u=2, d=5
    u, d, a = 2, 5, 1
    q_hits, q_ok, conv_tot, conv_ok = 0, 0, 0, 0
    for p in all3(d):
        D = p + (0,) * (d - len(p)) + (1,)
        w = pderiv(D)
        if pgcd(D, w) != (1,):
            continue
        d0, d1, d2 = thirds(D, 3)
        Delta = psub(pmul(d0, d2), pmul(d1, d1))
        M = psub(pmul(d0, d1), pmul((0, 1), pmul(d2, d2)))
        t_D = crt_cuberoot((0, (3 - a) % 3), D, irreds)
        for U in all3(u):
            G = pmod(pmul(t_D, pmul(U, U)), D)
            if len(G) - 1 == 2 * u and G[-1] == 1:
                U2 = pmul(U, U)
                F = padd(pmul(G, pmul(G, G)), pmul((0, a), pmul(U2, pmul(U2, U2))))
                E, rem = pdivmod(F, D)
                assert rem == ()
                e0, e1, e2 = thirds(E, 4)
                R = psub(pmul(d1, e2), pmul(d2, e1))
                DeltaE = psub(pmul(e0, e2), pmul(e1, e1))
                lhs1 = padd(pmul((a,), pmul(pmul(d2, d2), U2)), pmul(e2, w))
                lhs2 = padd(pmul((a,), pmul(pmul(e2, e2), U2)), pmul(d2, pderiv(E)))
                q_hits += 1
                if lhs1 == pmul((2,), pmul(R, Delta)) and lhs2 == pmul(R, DeltaE):
                    q_ok += 1
        if Delta and d2 and pgcd(d2, Delta) == (1,) and pgcd(M, Delta) == (1,):
            _, invM, _ = pextgcd(M, Delta)
            for U in all3(u):
                U2 = pmul(U, U)
                e2 = pmod(pmul(((3 - a) % 3,), pmul(d2, pmul(U2, invM))), Delta)
                e1, r1 = pdivmod(padd(pmul((a,), pmul(d2, U2)), pmul(e2, M)), Delta)
                e0, r0 = pdivmod(pmul((2,), padd(pmul(d0, e2), pmul(d1, e1))), d2)
                assert r1 == () and r0 == ()
                G = padd(pmul(d0, e0), padd(pmul((0, 1), pmul(d1, e2)), pmul((0, 1), pmul(d2, e1))))
                E = padd(
                    pmul(e0, pmul(e0, e0)),
                    padd(pmul((0, 1), pmul(e1, pmul(e1, e1))), pmul((0, 0, 1), pmul(e2, pmul(e2, e2)))),
                )
                F = padd(pmul(G, pmul(G, G)), pmul((0, a), pmul(U2, pmul(U2, U2))))
                assert pmul(D, E) == F
                is_hit = len(G) - 1 == 2 * u and G[-1] == 1
                is_short = len(e1) - 1 == 2 and e1[-1] == 1
                conv_tot += 1
                if is_hit == is_short:
                    conv_ok += 1
    assert q_ok == q_hits and conv_ok == conv_tot
    print(f"[2] Exact -Delta quotient (u=2, d=5): {q_ok}/{q_hits} PASS")
    print(f"[3] Delta-bucket converse iff (u=2, d=5): {conv_ok}/{conv_tot} PASS")

    # 4. (R_monic, rho) multi-basis lattice-orbit sign invariance
    for d_orb in [5, 6]:
        orbits = defaultdict(dict)
        for p in all3(d_orb):
            D = p + (0,) * (d_orb - len(p)) + (1,)
            if pgcd(D, pderiv(D)) != (1,):
                continue
            mu_D = (-1) ** len(factor_sqf(D, irreds))
            t_D = crt_cuberoot((0, 2), D, irreds)
            _, d1, d2 = thirds(D, 4)
            for U in all3(2):
                G = pmod(pmul(t_D, pmul(U, U)), D)
                if len(G) - 1 != 4 or G[-1] != 1:
                    continue
                U2 = pmul(U, U)
                F = padd(pmul(G, pmul(G, G)), pmul((0, 1), pmul(U2, pmul(U2, U2))))
                E, _ = pdivmod(F, D)
                _, e1, e2 = thirds(E, 4)
                R = psub(pmul(d1, e2), pmul(d2, e1))
                if not R or not d2 or not e2 or pgcd(d2, R) != (1,) or pgcd(e2, R) != (1,) or pgcd(U, R) != (1,):
                    continue
                Rm = tuple((c * R[-1]) % 3 for c in R)
                _, inv_d2, _ = pextgcd(d2, Rm)
                rho = pmod(pmul(d1, inv_d2), Rm)
                orbits[(Rm, rho)][(D, E)] = mu_D
        multi = [vals for vals in orbits.values() if len(vals) >= 2]
        same = sum(1 for vals in multi if len(set(vals.values())) == 1)
        assert same == len(multi)
        print(f"[4] Kubota orbit invariance (u=2, d={d_orb}): {same}/{len(multi)} multi-basis orbits uniform sign PASS")


if __name__ == "__main__":
    main()
