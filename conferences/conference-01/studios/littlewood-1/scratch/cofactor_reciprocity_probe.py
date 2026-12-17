"""Red-witness test of the Cofactor Quadratic Reciprocity miracle on M_4's j=0 off-diagonal!

Checks over F_3[T]:
1. Exact identity: for N = y1^2 t2 t3 t4 + y2^2 t1 t3 t4 - y3^2 t1 t2 t4 - y4^2 t1 t2 t3
   with N = c * b * Q (b, Q monic, c in {1, 2}, (b, Theta)=1, t_i pairwise coprime, (y_i, t_i)=1):
   Does (Theta / b) == eps(degs, lead_coeffs) * (c / Theta) * (Q / Theta) hold 100% identically?
2. Exact fourth moment of T_Q(a) = sum_{deg t = m-1} psi(-t_{m-1}) (Q / t) sum_{deg y < l} e(a * inv(t) * y^2 / Q)
   averaged over a mod Q (for irreducible and squarefree Q of degree q):
   Does (1/3^q) sum_{a != 0} |T_Q(a)|^4 stay O(3^{3m}) (Gaussian square-root!) instead of 3^{6m - q}?!
"""
import cmath
import math
import random

OMEGA = cmath.exp(2j * math.pi / 3.0)


def p_trim(a):
    a = [x % 3 for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def p_deg(a):
    return len(a) - 1


def p_add(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(len(a)):
        res[i] = (res[i] + a[i]) % 3
    for i in range(len(b)):
        res[i] = (res[i] + b[i]) % 3
    return p_trim(res)


def p_sub(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(len(a)):
        res[i] = (res[i] + a[i]) % 3
    for i in range(len(b)):
        res[i] = (res[i] - b[i]) % 3
    return p_trim(res)


def p_mul(a, b):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    res[i + j] = (res[i + j] + x * y) % 3
    return p_trim(res)


def p_divmod(a, b):
    a = list(a)
    db = p_deg(b)
    inv_lb = b[-1]  # in F_3, inv(1)=1, inv(2)=2
    q = [0] * max(0, len(a) - len(b) + 1)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        coef = (a[-1] * inv_lb) % 3
        q[shift] = coef
        for i, x in enumerate(b):
            a[shift + i] = (a[shift + i] - coef * x) % 3
        a = p_trim(a)
    return p_trim(q), a


def p_mod(a, b):
    return p_divmod(a, b)[1]


def p_gcd(a, b):
    while b:
        a, b = b, p_mod(a, b)
    if a and a[-1] == 2:
        a = [(2 * x) % 3 for x in a]
    return a


def p_inv_mod(a, m):
    r0, r1 = m, p_mod(a, m)
    t0, t1 = [], [1]
    while r1:
        q, r2 = p_divmod(r0, r1)
        t2 = p_sub(t0, p_mul(q, t1))
        r0, r1 = r1, r2
        t0, t1 = t1, t2
    if p_deg(r0) != 0:
        return None
    inv_c = r0[0]
    return p_mod([(x * inv_c) % 3 for x in t0], m)


def jacobi(a, b):
    """Exact Jacobi symbol (a / b) in F_3[T] for monic b (returns 0, 1, -1)."""
    a = p_mod(a, b)
    if not a:
        return 0 if p_deg(b) > 0 else 1
    if p_deg(b) == 0:
        return 1
    res = 1
    while p_deg(a) > 0:
        # pull out leading coeff of a: (c / b) = c^{deg b} (mod 3 -> {1, -1} for c in {1, 2})
        c = a[-1]
        if c == 2 and (p_deg(b) % 2 == 1):
            res = -res
        a_mon = [(x * c) % 3 for x in a]
        if (p_deg(a_mon) * p_deg(b)) % 2 == 1:
            res = -res
        a, b = p_mod(b, a_mon), a_mon
        if not a:
            return 0 if p_deg(b) > 0 else res
    # now a is nonzero constant a[0]
    if a[0] == 2 and (p_deg(b) % 2 == 1):
        res = -res
    return res


def e_frac(num, den):
    """Additive character e(num / den) = omega^{[T^{-1}](num/den)} for monic den."""
    r = p_mod(num, den)
    d = p_deg(den)
    # T^{-1} coeff of r / den is coeff of T^{d-1} in r
    c = r[d - 1] if len(r) == d else 0
    return OMEGA ** c


def all_polys_lt(deg_bound):
    """All polynomials of degree < deg_bound."""
    res = []
    for mask in range(3 ** deg_bound):
        p = []
        x = mask
        for _ in range(deg_bound):
            p.append(x % 3)
            x //= 3
        res.append(p_trim(p))
    return res


def monics_of_deg(d):
    res = []
    for p in all_polys_lt(d):
        res.append(p + [0] * (d - len(p)) + [1])
    return res


def is_squarefree(p):
    # derivative in F_3
    dp = p_trim([(i * p[i]) % 3 for i in range(1, len(p))])
    if not dp:
        return False
    return p_deg(p_gcd(p, dp)) == 0


def test_reciprocity_identity():
    random.seed(42)
    tested = 0
    mismatches = 0
    m = 3
    l = 2
    thetas = [p for p in all_polys_lt(m) if p_deg(p) >= 1]
    ys = [p for p in all_polys_lt(l) if p]
    for _ in range(400):
        ts = [random.choice(thetas) for _ in range(4)]
        # require pairwise coprime
        ok = True
        for i in range(4):
            for j in range(i + 1, 4):
                if p_deg(p_gcd(ts[i], ts[j])) > 0:
                    ok = False
        if not ok:
            continue
        yv = [random.choice(ys) for _ in range(4)]
        if any(p_deg(p_gcd(yv[i], ts[i])) > 0 for i in range(4)):
            continue
        t1, t2, t3, t4 = ts
        y1, y2, y3, y4 = yv
        N = p_sub(
            p_add(p_mul(p_mul(y1, y1), p_mul(t2, p_mul(t3, t4))),
                  p_mul(p_mul(y2, y2), p_mul(t1, p_mul(t3, t4)))),
            p_add(p_mul(p_mul(y3, y3), p_mul(t1, p_mul(t2, t4))),
                  p_mul(p_mul(y4, y4), p_mul(t1, p_mul(t2, t3))))
        )
        if not N or p_deg(N) < 2:
            continue
        # Try to find a nontrivial monic divisor b of N
        c = N[-1]
        N_mon = [(x * c) % 3 for x in N]
        # pick a small monic divisor b of N_mon (search degrees 1..deg(N)//2)
        b_found = None
        for db in range(1, p_deg(N_mon)):
            for cand in monics_of_deg(db):
                if not p_mod(N_mon, cand):
                    b_found = cand
                    break
            if b_found:
                break
        if not b_found:
            continue
        b = b_found
        Q, _ = p_divmod(N_mon, b)
        Theta = p_mul(p_mul(t1, t2), p_mul(t3, t4))
        if p_deg(p_gcd(b, Theta)) > 0:
            continue
        lhs = jacobi(Theta, b)
        # Predict RHS using our exact reciprocity formula!
        # Let ts_mon[i] be monic part of t_i, c_i = lead(t_i) in {1, 2}.
        # (Theta / b) = (prod c_i / b) * (Theta_mon / b)
        #             = (prod c_i)^{deg b} * (-1)^{deg Theta * deg b} * (b / Theta_mon)
        # And b * Q * c = N => (b / Theta_mon) = (c / Theta_mon) * (Q / Theta_mon) * (N / Theta_mon).
        # Compute (N / t_i_mon):
        # For i=0: N = y1^2 * t2*t3*t4 mod t1 => (N/t1_mon) = (t2*t3*t4 / t1_mon)
        # Product over i of (N / t_i_mon):
        #   (-1)^{deg t3 + deg t4} * prod_i (prod_{j!=i} c_j)^{deg t_i} * (-1)^{sum_{i<j} deg t_i deg t_j}
        cs = [t[-1] for t in ts]
        ds = [p_deg(t) for t in ts]
        t_mons = [[(x * t[-1]) % 3 for x in t] for t in ts]
        Theta_mon = p_mul(p_mul(t_mons[0], t_mons[1]), p_mul(t_mons[2], t_mons[3]))
        sign = 1
        # (prod c_i)^{deg b}
        c_prod = (cs[0] * cs[1] * cs[2] * cs[3]) % 3
        if c_prod == 2 and (p_deg(b) % 2 == 1):
            sign = -sign
        # (-1)^{deg Theta * deg b}
        if (sum(ds) * p_deg(b)) % 2 == 1:
            sign = -sign
        # (c / Theta_mon) = c^{sum ds}
        if c == 2 and (sum(ds) % 2 == 1):
            sign = -sign
        # (-1)^{d3 + d4}
        if (ds[2] + ds[3]) % 2 == 1:
            sign = -sign
        # prod_i (prod_{j!=i} c_j)^{d_i}
        for i in range(4):
            cj = 1
            for j in range(4):
                if j != i:
                    cj = (cj * cs[j]) % 3
            if cj == 2 and (ds[i] % 2 == 1):
                sign = -sign
        # (-1)^{sum_{i<j} d_i d_j}
        pair_sum = sum(ds[i] * ds[j] for i in range(4) for j in range(i + 1, 4))
        if pair_sum % 2 == 1:
            sign = -sign
        rhs = sign * jacobi(Q, Theta_mon)
        tested += 1
        if lhs != rhs:
            mismatches += 1
    print(f"Reciprocity identity check: tested={tested}, mismatches={mismatches}")


def test_T_Q_fourth_moment():
    # Test T_Q(a) = sum_{deg t = m-1} psi(-t_{m-1}) (Q / t_mon) sum_{deg y < l} e(a * inv(t) * y^2 / Q)
    # Wait: (Q / t_mon) is defined for monic t_mon; let's check both monic t and all deg t = m-1!
    for m, l, q in [(2, 1, 3), (2, 1, 4), (3, 1, 4), (3, 2, 4), (3, 2, 5)]:
        # pick 5 random monic squarefree (or irreducible) Q of degree q
        Qs = [Q for Q in monics_of_deg(q) if is_squarefree(Q)]
        random.seed(100 + m * 10 + q)
        sample_Qs = random.sample(Qs, min(4, len(Qs)))
        ts = [t for t in all_polys_lt(m) if p_deg(t) == m - 1]
        ys = all_polys_lt(l)
        num_terms = len(ts) * len(ys)  # ~ 2 * 3^{m-1+l}
        m2_list = []
        m4_list = []
        max_T_list = []
        for Q in sample_Qs:
            # precompute for each t coprime to Q: inv(t) mod Q, (Q / t_mon), psi(-t_{m-1})
            t_data = []
            for t in ts:
                invt = p_inv_mod(t, Q)
                if invt is None:
                    continue
                t_mon = [(x * t[-1]) % 3 for x in t]
                jq = jacobi(Q, t_mon)
                psi = OMEGA ** ((-t[-1]) % 3)
                # precompute invt * y^2 mod Q for all y
                vals = [p_mod(p_mul(invt, p_mul(y, y)), Q) for y in ys]
                t_data.append((psi * jq, vals))
            # evaluate T_Q(a) for all a mod Q (a != 0)
            s2 = 0.0
            s4 = 0.0
            mx = 0.0
            for a in all_polys_lt(q):
                if not a:
                    continue
                tot = 0j
                for w, vals in t_data:
                    inner = 0j
                    for v in vals:
                        inner += e_frac(p_mul(a, v), Q)
                    tot += w * inner
                mag2 = (tot.real * tot.real + tot.imag * tot.imag)
                s2 += mag2
                s4 += mag2 * mag2
                if math.sqrt(mag2) > mx:
                    mx = math.sqrt(mag2)
            cnt = 3 ** q - 1
            avg2 = s2 / cnt
            avg4 = s4 / cnt
            # Compare against square-root benchmark: E|T|^2 ~ num_terms, E|T|^4 ~ 2 * num_terms^2
            # Wait: y and -y give same y^2, so diagonal of |T|^2 is ~ 2 * num_terms!
            m2_list.append(avg2 / (2.0 * num_terms))
            m4_list.append(avg4 / (4.0 * num_terms * num_terms))
            max_T_list.append(mx / math.sqrt(2.0 * num_terms))
        print(f"m={m}, l={l}, q={q} (3^(m+l)={3**(m+l)}, 3^q={3**q}): "
              f"avg|T|^2/(2N)={[round(x,2) for x in m2_list]}, "
              f"avg|T|^4/(4N^2)={[round(x,2) for x in m4_list]}, "
              f"max|T|/sqrt(2N)={[round(x,2) for x in max_T_list]}")


if __name__ == "__main__":
    test_reciprocity_identity()
    print()
    test_T_Q_fourth_moment()
