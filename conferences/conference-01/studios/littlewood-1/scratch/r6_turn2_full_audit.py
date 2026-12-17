"""Round 6 Island 2 Turn 2 full audit script:
1. Exact + random verification of R3 005 symbol identity (Theta/b) = eps (beta/E) prod (Q E_i/v_i) over F_3[T].
2. Exhaustive R3 040 audit for Bill 3 with x = 4/5 (8/19 & 14/33), x = 13/17 (23/54), and x = 1/2 (4/9).
3. Exhaustive hybrid min(R3 029, TRUE R5 012) audit across ALL bad-prime branches (1A, 1B, 1C, 1D, 1X_A, 1X_B)
   with exact +(p_bad + M_0 - 2 Y)_+ wraparound term!
"""

import random
from fractions import Fraction
from itertools import combinations

# --- F_3[T] arithmetic ---
def trim(a):
    a = list(a)
    while a and a[-1] % 3 == 0:
        a.pop()
    return tuple(x % 3 for x in a)

def deg(a):
    return len(a) - 1

def poly_add(a, b):
    n = max(len(a), len(b))
    out = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % 3 for i in range(n)]
    return trim(out)

def poly_sub(a, b):
    n = max(len(a), len(b))
    out = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % 3 for i in range(n)]
    return trim(out)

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
    lb = b[-1]  # 1 or 2; inverse is itself in F_3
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
    return (tuple((x * inv) % 3 for x in r0),
            tuple((x * inv) % 3 for x in s0),
            tuple((x * inv) % 3 for x in t0))

def poly_inv_mod(a, m):
    g, s, _ = poly_extgcd(a, m)
    assert g == (1,), f"not invertible: gcd={g}"
    return poly_mod(s, m)

def poly_pow_mod(a, e, m):
    res = (1,)
    base = poly_mod(a, m)
    while e > 0:
        if e & 1:
            res = poly_mod(poly_mul(res, base), m)
        base = poly_mod(poly_mul(base, base), m)
        e >>= 1
    return res

def jacobi(a, b):
    """Jacobi symbol (a / b) in F_3[T], b monic nonzero."""
    assert b and b[-1] == 1
    a = poly_mod(a, b)
    res = 1
    while deg(b) > 0:
        if not a:
            return 0
        # Factor out leading coeff c of a: (c / b) = c^{deg b} in F_3
        c = a[-1]
        if c == 2 and (deg(b) % 2 == 1):
            res = -res
        a_monic = tuple((x * c) % 3 for x in a)
        if deg(a_monic) == 0:
            return res
        # Quadratic reciprocity in F_3[T]: (A/B)(B/A) = (-1)^{deg(A)*deg(B)} since (q-1)/2 = 1
        if (deg(a_monic) % 2 == 1) and (deg(b) % 2 == 1):
            res = -res
        a, b = poly_mod(b, a_monic), a_monic
    return res

def radical_monic(E):
    """Compute squarefree radical of monic E over F_3[T] by trial factoring small irreducibles / gcd."""
    # Simple exact radical for small degree in F_3[T]: factor by enumerating monic polys by degree
    cur = E
    rad = (1,)
    d = 1
    while deg(cur) > 0 and d <= deg(cur):
        # Iterate monic polynomials of degree d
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

def rand_poly(d, monic=False, nonzero=True):
    while True:
        if monic:
            p = tuple(random.randrange(3) for _ in range(d)) + (1,)
        else:
            p = trim([random.randrange(3) for _ in range(d + 1)])
        if (not nonzero) or (p and deg(p) == d):
            return p

def test_r3_005(n_trials=2000):
    random.seed(20260602)
    tested = 0
    eps_map = {}  # key = degrees & leads -> set of observed ratios
    exact_eps_ok = 0
    cong_ok = 0
    high_Q_power_cases = 0
    irreds = [(0, 1), (1, 1), (2, 1), (1, 0, 1), (2, 1, 1), (2, 2, 1), (1, 2, 0, 1)]
    attempts = 0
    while tested < n_trials and attempts < 50000:
        attempts += 1
        # Pick 1..2 bad primes to guarantee rich bad support (including high Q powers on R)
        bad_ps = random.sample(irreds, random.choice([1, 2]))
        # Build E_i as products of powers of bad_ps (with at least some shared / non-trivial)
        Es = []
        for _ in range(4):
            ei = (1,)
            for p in bad_ps:
                ex = random.choice([0, 0, 1, 2])
                for _ in range(ex):
                    ei = poly_mul(ei, p)
            Es.append(ei)
        E = (1,)
        for ei in Es:
            E = poly_mul(E, ei)
        R = radical_monic(E)
        # Pick pairwise coprime v_i coprime to R (allow non-monic theta_i via lead s_i in {1,2})
        vs = []
        v_leads = []
        ok = True
        for i in range(4):
            dv = random.choice([1, 2, 3])
            vi = rand_poly(dv, monic=True)
            if poly_gcd(vi, R) != (1,):
                ok = False
                break
            for prev in vs:
                if poly_gcd(vi, prev) != (1,):
                    ok = False
                    break
            if not ok:
                break
            vs.append(vi)
            v_leads.append(random.choice([1, 2]))
        if not ok:
            continue
        V = (1,)
        for vi in vs:
            V = poly_mul(V, vi)
        thetas = [poly_mul(poly_mul(Es[i], vs[i]), (v_leads[i],)) for i in range(4)]
        Theta = (1,)
        for th in thetas:
            Theta = poly_mul(Theta, th)
        # Pick y_i (allow bad prime factors or coprime, just need N != 0 and (V, N) = 1)
        ys = [rand_poly(random.choice([1, 2]), monic=False) for _ in range(4)]
        sigmas = [random.choice([1, 2]) for _ in range(4)]
        # Compute N = sum_i sigma_i (Theta / theta_i) y_i^2
        # Wait: let's check definition of N in R3 005!
        # Line 14: sum_i sigma_i (E/E_i) y_i^2 / v_i = c Q beta mod Q R
        # Multiply by V = prod v_i: sum_i sigma_i (E/E_i) (V/v_i) y_i^2 = c Q (V beta) = c Q b = N!
        # Wait: if theta_i = lead_i * E_i * v_i, then (Theta / theta_i) = (prod_{j!=i} lead_j) (E/E_i)(V/v_i).
        # Let's test BOTH monic theta_i (lead_i = 1) and arbitrary leads (absorb lead_i into sigma_i, or keep monic theta_i)!
        # Note R3 005 line 8: "taking all E_i monic", and theta_i can have leads absorbed or monic:
        # Let's check monic theta_i first, AND track leads!
        N = ()
        for i in range(4):
            term = (sigmas[i],)
            for j in range(4):
                if j != i:
                    term = poly_mul(term, poly_mul(Es[j], vs[j]))
            term = poly_mul(term, poly_mul(ys[i], ys[i]))
            N = poly_add(N, term)
        if not N:
            continue
        if poly_gcd(V, N) != (1,):
            continue
        # Ensure support(N, Theta) == support(R) (R3 005 line 5: E_i consists of all powers on support of (N, Theta))
        # Actually, R3 005 line 12 ONLY uses (V, N) = 1 and (b, R) = 1 (beta a unit mod R)!
        # Let's factor N = c * Q * b with Q, b monic and (b, R) = 1 (so Q carries ALL powers of R dividing N!)
        c_lead = N[-1]
        N_monic = tuple((x * c_lead) % 3 for x in N)
        # Put ALL factors of R dividing N_monic into Q, plus optionally extra factors of N_monic into Q
        Q = (1,)
        b = N_monic
        has_high_q = False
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
                has_high_q = True
        if deg(b) == 0 or poly_gcd(b, R) != (1,):
            continue
        # Also verify (N, Theta) has no primes in V: already checked (V, N) = 1!
        # Check Equation 1: sum_i sigma_i (E/E_i) y_i^2 / v_i === c Q beta mod Q R
        # where beta = b / V mod R (Wait: b / V mod R is only defined mod R, so Q*beta is defined mod Q*R!)
        QR = poly_mul(Q, R)
        beta_mod_R = poly_mod(poly_mul(b, poly_inv_mod(V, R)), R) if deg(R) > 0 else (1,)
        # LHS mod QR:
        lhs_cong = ()
        for i in range(4):
            e_bar = poly_divmod(E, Es[i])[0]
            num_i = poly_mul(poly_mul((sigmas[i],), e_bar), poly_mul(ys[i], ys[i]))
            inv_vi = poly_inv_mod(vs[i], QR)
            lhs_cong = poly_mod(poly_add(lhs_cong, poly_mul(num_i, inv_vi)), QR)
        rhs_cong = poly_mod(poly_mul(poly_mul((c_lead,), Q), beta_mod_R), QR)
        assert lhs_cong == rhs_cong, f"Congruence failed! lhs={lhs_cong}, rhs={rhs_cong}"
        cong_ok += 1

        # Check Equation 2: (Theta_monic / b) vs (beta_mod_R / E) * prod_i (Q E_i / v_i)
        # Note: (beta_mod_R / E) is well-defined because rad(E) = R!
        # Let's compute both sides with monic Theta_monic = E * V
        Theta_monic = poly_mul(E, V)
        lhs_sym = jacobi(Theta_monic, b)
        rhs_sym = jacobi(beta_mod_R, E) if deg(E) > 0 else 1
        for i in range(4):
            rhs_sym *= jacobi(poly_mul(Q, Es[i]), vs[i])
        assert lhs_sym in (-1, 1) and rhs_sym in (-1, 1), f"Zero symbol! lhs={lhs_sym}, rhs={rhs_sym}"
        ratio = lhs_sym * rhs_sym
        # Check what eps depends on! Derive exact formula for eps:
        # (E V / b) = (E / b) * (V / b)
        # (E / b) = (-1)^{deg E * deg b} (b / E) = (-1)^{deg E * deg b} (V beta / E) = (-1)^{deg E * deg b} (beta / E) (V / E)
        # (V / b) = (-1)^{deg V * deg b} (b / V) = (-1)^{deg V * deg b} (c Q / V) (N / V)  [since N = c Q b -> b = c^{-1} Q^{-1} N mod V, and c^{-1} = c in F_3]
        # (N / v_i) = (sigma_i (E/E_i) (V/v_i) y_i^2 / v_i) = (sigma_i / v_i) (E/E_i / v_i) (V/v_i / v_i)  [since (y_i, v_i) = 1 because (V, N) = 1!]
        # Product over i of (V/v_i / v_i) = prod_{i < j} (v_j/v_i)(v_i/v_j) = (-1)^{sum_{i<j} deg v_i * deg v_j}
        # Product over i of (E/E_i / v_i) = (E / V) * prod_i (E_i / v_i)
        # Combining (V / E) * (E / V) = (-1)^{deg E * deg V}!
        # So eps = (-1)^{deg(E)*deg(b) + deg(V)*deg(b) + deg(E)*deg(V) + sum_{i<j} deg(v_i)*deg(v_j)} * (c / V) * prod_i (sigma_i / v_i)!
        exp_sign = (deg(E) * deg(b) + deg(V) * deg(b) + deg(E) * deg(V)
                    + sum(deg(vs[i]) * deg(vs[j]) for i in range(4) for j in range(i + 1, 4))) % 2
        eps_exact = -1 if exp_sign else 1
        if c_lead == 2 and (deg(V) % 2 == 1):
            eps_exact = -eps_exact
        for i in range(4):
            if sigmas[i] == 2 and (deg(vs[i]) % 2 == 1):
                eps_exact = -eps_exact
        assert ratio == eps_exact, f"eps mismatch! ratio={ratio}, exact={eps_exact}"
        exact_eps_ok += 1
        key = (deg(E), tuple(deg(vi) for vi in vs), deg(b), c_lead, tuple(sigmas))
        eps_map.setdefault(key, set()).add(ratio)
        if has_high_q:
            high_Q_power_cases += 1
        tested += 1
    multi = [k for k, v in eps_map.items() if len(v) > 1]
    print(f"=== CHECK 1: R3 005 Symbol Identity Machine Test ===")
    print(f"  Trials passed: {tested}/{n_trials} (high Q-power on R cases: {high_Q_power_cases})")
    print(f"  Congruence exact matches: {cong_ok}/{tested}")
    print(f"  Closed-form eps exact matches: {exact_eps_ok}/{tested}")
    print(f"  Keys with >1 eps value: {len(multi)}")

# --- CHECK 2 & 3: Exhaustive R3 040 (variable x) + Full Hybrid min(R3 029, TRUE R5 012) ---
def partitions_4(A):
    res = []
    for e0 in range(A, -1, -1):
        for e1 in range(min(e0, A - e0), -1, -1):
            for e2 in range(min(e1, A - e0 - e1), -1, -1):
                e3 = A - e0 - e1 - e2
                if 0 <= e3 <= e2:
                    res.append((e0, e1, e2, e3))
    return res

def run_040_and_hybrid(x_val, label, max_aq=10):
    """Test BOTH:
    (a) Pure R3 040 with Bill 3 coefficient x_val (excl. single paid exception (3,2,0,(3,0,0,0),3)).
    (b) Full hybrid min(R3 029, TRUE R5 012) with ALL branches:
        Form 1A: (...)_+ = 0, x >= 0, M >= Y  -> -1.5 q + 0.5 p + 0.5 h - 2 e - 1.5 s
        Form 1B: (...)_+ > 0, x >= 0, M >= Y  -> -1.5 q + 1.5 p + 0.5 h - 3 e + 0.5 s
        Form 1C: (...)_+ = 0, x >= 0, M < Y   -> -1.5 q + 0.5 p + 0.5 h - 1.5 e - 2 s  (has -0.25m global bonus too!)
        Form 1D: (...)_+ > 0, x >= 0, M < Y   -> -1.5 q + 1.5 p + 0.5 h - 2.5 e        (has -0.25m global bonus too!)
        Form 1X_A: (...)_+ = 0, x < 0, M >= Y -> +0.5 q - 1.5 p - 1.5 h - 4 e - 3.5 s  (ref 5.75m - 0.5 beta <= 1.5 beta + 2.75m)
        Form 1X_B: (...)_+ > 0, x < 0, M >= Y -> +0.5 q - 0.5 p - 1.5 h - 5 e - 1.5 s  (ref 5.75m - 0.5 beta <= 1.5 beta + 2.75m)
        Wait: ALSO check separately without 1X (x >= 0 only) and WITH 1X so we see whether 1X ever binds!
    """
    r040_pos = []
    max_theta_xge0 = Fraction(0)
    worst_xge0 = None
    max_theta_all = Fraction(0)
    worst_all = None
    paid_info = None
    for A in range(1, max_aq + 1):
        for q in range(1, max_aq + 1):
            for parts in partitions_4(A):
                if parts[0] < A - q:
                    continue
                f_range = [0] if (A % 2 == 1) else list(range(0, q + 2))
                for f in f_range:
                    C = Fraction(1) + Fraction(A % 2, 2) if f == 0 else Fraction(2 - f)
                    B = q + 1 - f - A
                    Xs_old, Xs_new_ge0, Xs_new_all, Ys = [], [], [], []
                    for e in parts:
                        num = e - max(A - q, min(e, A - e))
                        s = max(1 if e == A else 0, (num + 1) // 2 if num > 0 else 0)
                        p = max(0, B + e - 2 * s)
                        h = (q + e - p) % 2
                        b1_old = -Fraction(q) + Fraction(2, 5) * h - e - 3 * s
                        b1A = -Fraction(3, 2) * q + Fraction(1, 2) * p + Fraction(1, 2) * h - 2 * e - Fraction(3, 2) * s
                        b1B = -Fraction(3, 2) * q + Fraction(3, 2) * p + Fraction(1, 2) * h - 3 * e + Fraction(1, 2) * s
                        b1C = -Fraction(3, 2) * q + Fraction(1, 2) * p + Fraction(1, 2) * h - Fraction(3, 2) * e - 2 * s
                        b1D = -Fraction(3, 2) * q + Fraction(3, 2) * p + Fraction(1, 2) * h - Fraction(5, 2) * e
                        b1XA = Fraction(1, 2) * q - Fraction(3, 2) * p - Fraction(3, 2) * h - 4 * e - Fraction(7, 2) * s
                        b1XB = Fraction(1, 2) * q - Fraction(1, 2) * p - Fraction(3, 2) * h - 5 * e - Fraction(3, 2) * s
                        b2 = -Fraction(q) - 2 * e - 2 * s
                        b3 = -x_val * q - 2 * p - 2 * e - 4 * s
                        Xs_old.append(C + max(b1_old, b2, b3))
                        Xs_new_ge0.append(C + max(b1A, b1B, b1C, b1D, b2, b3))
                        Xs_new_all.append(C + max(b1A, b1B, b1C, b1D, b1XA, b1XB, b2, b3))
                        if p == 0 and (q + e) % 2 == 1:
                            Ys.append(None)
                        else:
                            Ys.append(C + Fraction(q, 2) - 2 * p - 4 * e - 4 * s)
                    valid_idx = [i for i in range(4) if Ys[i] is not None]
                    for l in range(0, len(valid_idx) + 1):
                        for comb in combinations(valid_idx, l):
                            cset = set(comb)
                            s_old = sum(Ys[i] if i in cset else Xs_old[i] for i in range(4))
                            s_ge0 = sum(Ys[i] if i in cset else Xs_new_ge0[i] for i in range(4))
                            s_all = sum(Ys[i] if i in cset else Xs_new_all[i] for i in range(4))
                            is_paid = (A, q, f, parts, l) == (3, 2, 0, (3, 0, 0, 0), 3)
                            if is_paid:
                                paid_info = (s_old, s_ge0, s_all)
                                continue
                            if s_old > 0:
                                r040_pos.append((s_old, A, q, f, parts, l))
                            if s_ge0 > 0:
                                if s_old >= 0:
                                    th = Fraction(999)
                                else:
                                    th = s_ge0 / (s_ge0 - s_old)
                                if th > max_theta_xge0:
                                    max_theta_xge0 = th
                                    worst_xge0 = (th, s_old, s_ge0, A, q, f, parts, l)
                            if s_all > 0:
                                if s_old >= 0:
                                    th = Fraction(999)
                                else:
                                    th = s_all / (s_all - s_old)
                                if th > max_theta_all:
                                    max_theta_all = th
                                    worst_all = (th, s_old, s_all, A, q, f, parts, l)
    print(f"\n=== CHECK 2: {label} (x = {x_val}, A,q in 1..{max_aq}) ===")
    print(f"  Pure R3 040 positive cases (excl. paid (3,2,0,(3,0,0,0),3)): {len(r040_pos)}")
    if r040_pos:
        r040_pos.sort(reverse=True)
        for item in r040_pos[:5]:
            print(f"    040 pos: {item}")
    print(f"  Paid exception (3,2,0,(3,0,0,0),3): s_old={paid_info[0]}, s_new(x>=0)={paid_info[1]}, s_new(all)={paid_info[2]}")
    print(f"  Hybrid (x>=0 forms 1A..1D): max_theta = {max_theta_xge0} = {float(max_theta_xge0):.4f}, worst = {worst_xge0}")
    if max_theta_xge0 <= 1:
        bmax = Fraction(17, 10) - Fraction(1, 10) * max_theta_xge0
        dmax = (8 - 2 * bmax) / (3 * (7 - 2 * bmax))
        print(f"    -> beta/m = {bmax} = {float(bmax):.5f}, d/n = {dmax} = {float(dmax):.6f}")
    print(f"  Hybrid (ALL forms incl. 1XA/1XB): max_theta = {max_theta_all} = {float(max_theta_all):.4f}, worst = {worst_all}")
    if max_theta_all <= 1:
        bmax2 = Fraction(17, 10) - Fraction(1, 10) * max_theta_all
        dmax2 = (8 - 2 * bmax2) / (3 * (7 - 2 * bmax2))
        print(f"    -> beta/m = {bmax2} = {float(bmax2):.5f}, d/n = {dmax2} = {float(dmax2):.6f}")

if __name__ == "__main__":
    test_r3_005(2000)
    run_040_and_hybrid(Fraction(4, 5), "8/19 and 14/33", max_aq=10)
    run_040_and_hybrid(Fraction(13, 17), "23/54", max_aq=10)
    run_040_and_hybrid(Fraction(1, 2), "4/9", max_aq=10)
