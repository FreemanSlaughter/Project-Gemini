"""Exact F_3[T] twin-prime bucketing by (W*, eps) at n = 9 and n = 12,
plus exhaustive verification of the integrable-square parametrization
W = a V^2 <=> V = +- U(T^3) (A(T^3) - T B(T^3))^2.
"""

from collections import defaultdict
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


def poly_divmod(a, b):
    a = list(a)
    db = len(b) - 1
    inv_lb = b[-1]
    if len(a) - 1 < db:
        return [0], a
    q = [0] * (len(a) - db)
    while len(a) - 1 >= db and a != [0]:
        shift = len(a) - 1 - db
        coef = (a[-1] * inv_lb) % 3
        q[shift] = coef
        for i in range(db + 1):
            a[shift + i] = (a[shift + i] - coef * b[i]) % 3
        trim(a)
    return trim(q), a


def poly_gcd(a, b):
    while b != [0]:
        a, b = b, poly_rem(a, b)
    if a != [0]:
        inv = a[-1]
        a = [(x * inv) % 3 for x in a]
    return a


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


def int_to_monic(idx, n):
    c = [0] * (n + 1)
    v = idx
    for i in range(n):
        c[i] = v % 3
        v //= 3
    c[n] = 1
    return c


def sieve_irreds_up_to(max_deg):
    # Return dict deg -> list of monic irred coeff lists
    by_deg = {}
    for d in range(1, max_deg + 1):
        total = 3 ** d
        comp = bytearray(total)
        for dp in range(1, d // 2 + 1):
            dq = d - dp
            p3 = [3 ** i for i in range(d)]
            for pc in by_deg[dp]:
                # Multiply pc by all monic polys of degree dq
                for qidx in range(3 ** dq):
                    # Fast inline mul
                    v = qidx
                    # build prod coeffs mod 3
                    prod = [0] * (d + 1)
                    for j in range(dq):
                        qj = v % 3
                        v //= 3
                        if qj:
                            for i, pi in enumerate(pc):
                                if pi:
                                    prod[i + j] += pi * qj
                    for i, pi in enumerate(pc):
                        if pi:
                            prod[i + dq] += pi
                    idx = 0
                    for k in range(d):
                        idx += (prod[k] % 3) * p3[k]
                    comp[idx] = 1
        by_deg[d] = [int_to_monic(i, d) for i in range(total) if not comp[i]]
    return by_deg


def fast_sieve_degree(n, small_irreds_by_deg):
    """Return bytearray is_prime of length 3^n for monic deg-n polys over F_3."""
    total = 3 ** n
    is_prime = bytearray([1]) * total
    p3 = [3 ** i for i in range(n)]
    # Precompute small powers for fast base-3 poly mul?
    # Even simpler: multiply each small prime P (deg dp <= n//2) by all monic Q of deg n - dp.
    # For dp = 1, 2, 3, iterate directly over Q coeffs via nested recursion or base-3 stepping!
    # Actually let us precompute for each prime P its shift table:
    # Multiplying Q = sum q_j T^j + T^{dq} by P = sum p_i T^i gives
    # sum q_j (T^j P) + T^{dq} P.
    # In F_3^n (mod T^n), we can add digit-by-digit using a base-3 lookup table?
    # Or use 2-bit-per-trit bit-packing (12 trits = 24 bits!) for O(1) F_3 vector addition!!
    # Let us do simple nested loop via DP over Q digits: adding q_j * (T^j P) mod 3!
    # Wait: even simpler, encode a degree-<n poly in 2*n bits (2 bits per trit),
    # and add two F_3 vectors? Wait: base-3 recursion on j = 0..dq-1 only touches ONE term per node
    # (3 ops per multiple, NOT n ops!!).
    for dp in range(1, n // 2 + 1):
        dq = n - dp
        for pc in small_irreds_by_deg[dp]:
            # Compute base vector = (T^{dq} * P) mod T^n (list of length n)
            base = [0] * n
            for i in range(dp):
                if i + dq < n:
                    base[i + dq] = pc[i]
            # Recursive walk over j = dq-1 down to 0, maintaining current poly coeffs?
            # Actually maintaining current integer idx in base 3 is even faster if we just
            # keep a small array `cur` of n trits and update only the dp+1 positions affected!
            # Wait: for dp=1, dq=11, updating 2 trits takes 2 ops per multiple -> 531k*3*2 = 3M ops (~0.2s)!
            # Better: recurse only down to j=0 with a precomputed list of (pos, val) for each j!
            shifts = []
            for j in range(dq):
                s = []
                for i, pi in enumerate(pc):
                    if pi and i + j < n:
                        s.append((i + j, pi))
                shifts.append(s)

            # Actually, for any prime P, multiples of P mod T^n form an affine subspace of F_3^n
            # of dimension dq! To enumerate all 3^{dq} elements fast in Python:
            # Start with the list of 1 element [base_coeffs], and for each j in 0..dq-1,
            # double/triple the list! That uses Python list/int operations cleanly and avoids
            # recursion overhead!
            # Encode each poly as a Python int in base 4 (2 bits per trit) or just base-3 index?
            # Wait: base-3 addition cannot be done by int addition because of carries,
            # UNLESS we store trits in a tuple or do two halves (low 6 trits + high 6 trits) with a 729x729 add table!!
            # YES!! 3^6 = 729! Precomputing a 729x729 F_3^6 addition table takes 0.05s and makes
            # 12-trit F_3 addition literally TWO table lookups!
            pass
    return is_prime


def build_add_table(k):
    """Build (3^k) x (3^k) F_3^k addition table."""
    m = 3 ** k
    # Represent each index as k trits
    trits = []
    for idx in range(m):
        v = idx
        t = [0] * k
        for i in range(k):
            t[i] = v % 3
            v //= 3
        trits.append(t)
    p3 = [3 ** i for i in range(k)]
    # Build recursively: add_table for k from k-1
    tbl = [[0] * m for _ in range(m)]
    # Use small-step recursion: split k into 1 + (k-1)
    if k == 0:
        return [[0]]
    sub = build_add_table(k - 1)
    ms = 3 ** (k - 1)
    for a_hi in range(3):
        for b_hi in range(3):
            s_hi = ((a_hi + b_hi) % 3) * ms
            a_off = a_hi * ms
            b_off = b_hi * ms
            for a_lo in range(ms):
                row_dst = tbl[a_off + a_lo]
                row_sub = sub[a_lo]
                for b_lo in range(ms):
                    row_dst[b_off + b_lo] = s_hi + row_sub[b_lo]
    return tbl


def fast_sieve_split(n, small_irreds_by_deg):
    """Super fast F_3[T] sieve using split-half F_3 addition table."""
    k_lo = n // 2
    k_hi = n - k_lo
    m_lo = 3 ** k_lo
    add_lo = build_add_table(k_lo)
    add_hi = add_lo if k_hi == k_lo else build_add_table(k_hi)

    def coeffs_to_pair(c):
        lo = 0
        for i in range(k_lo - 1, -1, -1):
            lo = lo * 3 + (c[i] % 3)
        hi = 0
        for i in range(n - 1, k_lo - 1, -1):
            hi = hi * 3 + (c[i] % 3)
        return lo, hi

    total = 3 ** n
    is_prime = bytearray([1]) * total

    for dp in range(1, n // 2 + 1):
        dq = n - dp
        for pc in small_irreds_by_deg[dp]:
            # base = T^{dq} * pc mod T^n
            base = [0] * n
            for i in range(dp):
                if i + dq < n:
                    base[i + dq] = pc[i]
            blo, bhi = coeffs_to_pair(base)
            # Basis vectors v_j = (T^j * pc) mod T^n for j = 0..dq-1
            los = [blo]
            his = [bhi]
            for j in range(dq):
                v1 = [0] * n
                v2 = [0] * n
                for i, pi in enumerate(pc):
                    if pi and i + j < n:
                        v1[i + j] = pi
                        v2[i + j] = (2 * pi) % 3
                v1lo, v1hi = coeffs_to_pair(v1)
                v2lo, v2hi = coeffs_to_pair(v2)
                r1lo = add_lo[v1lo]
                r1hi = add_hi[v1hi]
                r2lo = add_lo[v2lo]
                r2hi = add_hi[v2hi]
                los = los + [r1lo[x] for x in los] + [r2lo[x] for x in los]
                his = his + [r1hi[x] for x in his] + [r2hi[x] for x in his]
            for lo, hi in zip(los, his):
                is_prime[hi * m_lo + lo] = 0
    return is_prime


def factor_squarefree_odd_part(w, primes_list):
    """Given nonzero poly w over F_3[T], return (lc, W*, V) with w = lc * W* * V^2,
    W* monic squarefree, V monic."""
    lc = w[-1]
    cur = [(x * lc) % 3 for x in w]  # make monic
    wstar = [1]
    vpoly = [1]
    for p in primes_list:
        dp = len(p) - 1
        if dp > len(cur) - 1:
            break
        cnt = 0
        while True:
            q, r = poly_divmod(cur, p)
            if r == [0]:
                cur = q
                cnt += 1
            else:
                break
        if cnt > 0:
            if cnt % 2 == 1:
                wstar = poly_mul(wstar, p)
            for _ in range(cnt // 2):
                vpoly = poly_mul(vpoly, p)
    # If remaining cur has degree > 0, it is a prime of degree > max in primes_list
    if len(cur) > 1:
        wstar = poly_mul(wstar, cur)
    return lc, wstar, vpoly


def poly_deriv(c):
    if len(c) <= 1:
        return [0]
    res = [(i * c[i]) % 3 for i in range(1, len(c))]
    return trim(res)


def chi3(x):
    x %= 3
    if x == 0:
        return 0
    return 1 if x == 1 else -1


def test_integrable_squares(max_v_deg=5):
    """Exhaustively check every monic/nonzero V of deg <= max_v_deg:
    [T^{3k+2}] V^2 == 0 for all k  <=>  V = c * U(T^3) * (A(T^3) - T B(T^3))^2."""
    # Generate all parametrized V up to deg max_v_deg
    param_set = set()
    # 3*dU + 6*dAB? Actually V = c * U(T^3) * (A(T^3)^2 + T A(T^3) B(T^3) + T^2 B(T^3)^2)
    # Wait: deg(A^2) = 6*dA, deg(T^2 B^2) = 6*dB + 2.
    # Let us range over U, A, B in F_3[S] of degree <= max_v_deg // 3 + 1
    max_s = max_v_deg // 3 + 1
    polys_s = [[0]]
    for d in range(max_s + 1):
        for lc in (1, 2):
            for idx in range(3 ** d):
                c = [0] * (d + 1)
                v = idx
                for i in range(d):
                    c[i] = v % 3
                    v //= 3
                c[d] = lc
                polys_s.append(c)

    def subst_t3(p):
        if p == [0]:
            return [0]
        res = [0] * (3 * (len(p) - 1) + 1)
        for i, x in enumerate(p):
            res[3 * i] = x
        return trim(res)

    polys_t3 = [subst_t3(p) for p in polys_s]
    for u in polys_t3:
        if u == [0]:
            continue
        du = len(u) - 1
        if du > max_v_deg:
            continue
        for a in polys_t3:
            for b in polys_t3:
                if a == [0] and b == [0]:
                    continue
                # lin = A(T^3) - T B(T^3) = A(T^3) + 2 T B(T^3)
                tb = [0] + [(2 * x) % 3 for x in b] if b != [0] else [0]
                m = max(len(a), len(tb))
                lin = [0] * m
                for i in range(len(a)):
                    lin[i] = (lin[i] + a[i]) % 3
                for i in range(len(tb)):
                    lin[i] = (lin[i] + tb[i]) % 3
                trim(lin)
                lin2 = poly_mul(lin, lin)
                v = poly_mul(u, lin2)
                if len(v) - 1 <= max_v_deg:
                    # add both +v and -v
                    param_set.add(tuple(v))
                    param_set.add(tuple((2 * x) % 3 for x in v))

    # Exhaustively find all nonzero V of deg <= max_v_deg whose square has zero T^{3k+2} coeffs
    actual_set = set()
    for d in range(max_v_deg + 1):
        for lc in (1, 2):
            for idx in range(3 ** d):
                c = [0] * (d + 1)
                val = idx
                for i in range(d):
                    c[i] = val % 3
                    val //= 3
                c[d] = lc
                v2 = poly_mul(c, c)
                ok = True
                for j in range(2, len(v2), 3):
                    if v2[j] != 0:
                        ok = False
                        break
                if ok:
                    actual_set.add(tuple(c))
    print(f"Integrable squares V^2 check (deg V <= {max_v_deg}): actual={len(actual_set)}, param={len(param_set)}, exact_match={actual_set == param_set}")
    if actual_set != param_set:
        print("  actual - param:", len(actual_set - param_set), list(actual_set - param_set)[:3])
        print("  param - actual:", len(param_set - actual_set), list(param_set - actual_set)[:3])


def run_twin_bucketing(n, small_irreds_by_deg):
    t0 = time.time()
    is_prime = fast_sieve_split(n, small_irreds_by_deg)
    pi_n = sum(is_prime)
    expected_pi = None
    # Compute exact twins (F, F+1): F and F+1 differ only in constant term (mod 3)!
    # In base-3 index, constant term is idx % 3!
    # So if idx % 3 in {0, 1}, F+1 is idx+1; if idx % 3 == 2, F+1 is idx-2.
    total = 3 ** n
    twins_total = 0
    for idx in range(total):
        if is_prime[idx]:
            nxt = idx + 1 if (idx % 3) < 2 else idx - 2
            if is_prime[nxt]:
                twins_total += 1
    print(f"\n=== F_3[T] twins (F, F+1) at n = {n}: pi({n}) = {pi_n}, total twins = {twins_total} ({time.time()-t0:.2f}s) ===")

    # Build list of small primes for factoring derivatives W (deg <= n-1, but we only need primes up to deg (n-1)//2)
    primes_for_w = []
    for d in range(1, (n - 1) // 2 + 1):
        primes_for_w.extend(small_irreds_by_deg[d])

    # Precompute HL local factor for each prime P:
    # For twin primes (F, F+1) over F_3[T]:
    # Generic HL constant C_2 = prod_{P} (1 - 1/(|P|-1)^2) * ... wait:
    # Actually compare against UNCONDITIONAL generic twin density:
    # At prime P: random pair (F, F+1) avoids P iff F mod P not in {0, -1}, prob (|P|-2)/|P|.
    # Wait: if F has fixed derivative W = c W* V^2, then for P | W, F and F+1 avoid P iff
    # (G^3 + F_0) mod P not in {0, -1}, which has the EXACT SAME prob (|P|-2)/|P|!
    # So on EVERY fixed-derivative slice (size 3^{n/3} for 3|n), the standard HL prediction
    # (ignoring parity!) is simply: twins_total / (3^n) * slice_size = (twins_total / 3^{2n/3})!!
    # Wait: even better, check exact HL = (pi_n / 3^n)^2 * C_2 * 3^n where C_2 = prod_P (|P|(|P|-2)/(|P|-1)^2).
    C2 = 1.0
    for d in range(1, min(6, n // 2) + 1):
        for _ in small_irreds_by_deg[d]:
            qp = 3 ** d
            C2 *= qp * (qp - 2) / ((qp - 1) ** 2)
    hl_per_poly = ((pi_n / total) ** 2) * C2
    print(f"  Empirical twins/poly = {twins_total/total:.6e}, HL/poly (primes<=deg {min(6, n//2)}) = {hl_per_poly:.6e}, ratio = {(twins_total/total)/hl_per_poly:.4f}")

    # Now bucket ALL slices (identified by W = F', deg W <= n-1)!
    # Notice F and F+1 have the EXACT same derivative W!
    # A slice with fixed W has 3^{n/3} monic polynomials F (for 3 | n, since c_{3j} for j=0..n/3-1 are free!).
    # Wait: we can iterate over ALL 3^n polynomials F, OR iterate over the 3^{2n/3} derivatives W!
    # Even simpler: map each derivative W (only the non-multiple-of-3 positions of F, i.e., 2n/3 trits!)
    # Wait: for n = 12, 2n/3 = 8, so there are ONLY 3^8 = 6,561 derivatives W!!
    # That means we only factor 6,561 polynomials W (0.2s!), NOT 531,441!!
    k = n // 3
    slice_size = 3 ** k
    non3_pos = [i for i in range(n) if i % 3 != 0]
    mult3_pos = [i for i in range(n) if i % 3 == 0]
    p3 = [3 ** i for i in range(n)]

    # Precompute all 3^k offsets for the free cube part G(T^3) (mult3_pos)
    cube_offsets = [0]
    for pos in mult3_pos:
        step = p3[pos]
        cube_offsets = cube_offsets + [x + step for x in cube_offsets] + [x + 2 * step for x in cube_offsets]
    # Note: pos=0 is always in mult3_pos, so F+1 stays inside the SAME slice!
    # Wait: let us double check: for idx in slice, nxt = idx + 1 if idx%3 < 2 else idx - 2 is in the same slice!

    # Stats bucketed by (deg(W*), W*_str if deg<=2 else f"deg{deg}", eps)
    # Also compute exact R_parity(W*, eps) for each W*!
    bucket_twins = defaultdict(int)
    bucket_slices = defaultdict(int)
    bucket_primes = defaultdict(int)
    bucket_pred = {}

    for widx in range(3 ** len(non3_pos)):
        # Construct base poly F_0 (with 0 at mult3_pos and lc=1 at T^n)
        v = widx
        f0_coeffs = [0] * (n + 1)
        f0_coeffs[n] = 1
        base_idx = 0
        for pos in non3_pos:
            dgt = v % 3
            v //= 3
            f0_coeffs[pos] = dgt
            base_idx += dgt * p3[pos]
        W = poly_deriv(f0_coeffs)
        if W == [0]:
            key = (-1, "W=0", 0)
            r_par = 0.0
        else:
            lc, wstar, vpoly = factor_squarefree_odd_part(W, primes_for_w)
            dw = len(wstar) - 1
            # Compute slice prefactor eps = (-1)^n * chi(-1)^{n(n-1)/2 + n*dw} * chi(lc)^n
            # Note chi3(-1) = -1
            sign_exp = (n * (n - 1) // 2 + n * dw) % 2
            eps = ((-1) ** n) * ((-1) ** sign_exp) * (chi3(lc) ** n)

            # Compute exact R_parity(W*, eps) for dw <= 2 (and general factored W*!)
            # Factor wstar into irreducibles (it is squarefree!)
            wfacs = []
            tmp = list(wstar)
            for p in primes_for_w:
                if len(p) - 1 > len(tmp) - 1:
                    break
                q, r = poly_divmod(tmp, p)
                if r == [0]:
                    wfacs.append(p)
                    tmp = q
            if len(tmp) > 1:
                wfacs.append(tmp)
            mu_w = (-1) ** len(wfacs)
            # (-1 / W*) = prod_{P | W*} (-1)^{(3^{deg P} - 1)/2} = prod (-1)^{deg P} since (3^d - 1)/2 == d mod 2!
            chi_neg1_w = (-1) ** dw
            denom = 1
            for p in wfacs:
                denom *= (3 ** (len(p) - 1) - 2)
            r_par = 1.0 + (mu_w * (1 - eps - eps * chi_neg1_w)) / denom if dw > 0 else (4.0 if eps == -1 else 0.0)

            if dw == 0:
                label = "1"
            elif dw <= 2:
                label = f"deg{dw}({len(wfacs)}p)"
            else:
                label = f"deg{dw}"
            key = (dw, label, eps, round(r_par, 6))
            bucket_pred[key] = r_par

        # Count primes and twins on this slice!
        p_cnt = 0
        t_cnt = 0
        for off in cube_offsets:
            idx = base_idx + off
            if is_prime[idx]:
                p_cnt += 1
                nxt = idx + 1 if (idx % 3) < 2 else idx - 2
                if is_prime[nxt]:
                    t_cnt += 1
        bucket_twins[key] += t_cnt
        bucket_primes[key] += p_cnt
        bucket_slices[key] += 1

    print(f"  Bucketed by (deg W*, type, eps, R_parity_pred): [slice_size = {slice_size}, HL/slice = {hl_per_poly * slice_size:.3f}]")
    for key in sorted(bucket_slices.keys()):
        if key[0] == -1:
            print(f"    W=0: slices={bucket_slices[key]}, primes={bucket_primes[key]}, twins={bucket_twins[key]}")
            continue
        dw, label, eps, r_par = key
        nsl = bucket_slices[key]
        tw = bucket_twins[key]
        pr = bucket_primes[key]
        hl_exp = hl_per_poly * slice_size * nsl
        emp_mult = tw / hl_exp if hl_exp > 0 else 0.0
        emp_over_avg = (tw / (nsl * slice_size)) / (twins_total / total)
        if dw <= 4 or n == 9:
            print(f"    degW*={dw:2d} {label:10s} eps={eps:+d} | slices={nsl:4d} primes={pr:6d} twins={tw:5d} | obs/HL={emp_mult:.4f} obs/avg={emp_over_avg:.4f} pred_R={r_par:.4f}")


if __name__ == "__main__":
    test_integrable_squares(max_v_deg=5)
    small = sieve_irreds_up_to(6)
    for d in range(1, 7):
        print(f"  pi_3({d}) = {len(small[d])}")
    run_twin_bucketing(9, small)
    run_twin_bucketing(12, small)
