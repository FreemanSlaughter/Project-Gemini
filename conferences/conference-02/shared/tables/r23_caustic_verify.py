#!/usr/bin/env python3
"""
Zero-dependency, zero-float, exact rational (fractions.Fraction) certificate verifier
and falsifiable red-witness test suite for Caustic-Vernier's Type II / Parity Foundation Report.

Certifies:
  C1: 021 missing energy (E(a_true)=0, E(a_Sel)=0, E(a_0)=0, E(a_1)=71/22500) + 027 folded stick
      + a_Sel passing all 373 ordinary Type I prefixes <= 13 on n=15.
  C2: Exact rational bilinear-moduli audit proving 035's rigid (1/5, 1/3) pair (sum 8/15)
      violates BFI Thm 8, Maynard I Thm 1.1, Lichtman 2022 Thm 1.4, Lichtman 2025 ANT Def 2.4,
      and BFI Thm 10.
  C3: Exact rational primal witness on n=20, m=10 (exact gamma=1/2) with a(20)=0, 0<=a<=6,
      all 139 half-level prefix equations == 0, and rigorously bracketed R(1; a) > +1/100 > 0
      (plus R(1; a_Sel) < -1 < 0), proving exact R(1)=0 feasibility by convexity.
  C4: Exact rational dual certificates on n=15 (Paper-04 kernel class) proving
      max R(1) < -24/100 (bounded 0<=a<=2) and max R(1) < -15/100 (nonnegative a>=0).
  C5a: Exact rational 32-variable primal witness on n=20, m=10 (exact gamma=1/2)
       passing ALL 139 Type I prefixes AND TRUE Ford-Maynard Type II on [5, 7]
       ([0.25, 0.35], fixing 595/627 partitions to a=1), with a(20)=0 and 0<=a<=5.
  C5b: Exact rational zero-sign-flip dual certificate on the SAME n=20, m=10 + Type II [5, 7]
       proving bounded 0<=a<=2 forces a(20) >= 12/25 = 0.48 (genuine gap opens!).
  C5c: Exact rational dual synergy certificate on the SAME n=20, m=10 + Type II [5, 7]
       proving UNBOUNDED a>=0 with a(20)=0 satisfies R(1) <= -2/3 (Type II + Pouly j=1!).
  C6: Exact rational zero-sign-flip dual certificate on FULL (6.2) n=20, m=10 (nu=0),
      bounded 0<=a<=2, a(20)=0 proving R(1) <= -3/10 (-0.30295).
  C7a: Exact rational 50-variable primal witness on n=24, m=12, k_min=4 (gamma=1/2 +
       small-factor Type II [0, 1/6], Ford-Maynard Thm 2.4 regime): a(24)=0, 0<=a<=5/2, 20/20 prefixes==0.
  C7b: Exact rational zero-sign-flip dual on the SAME n=24, m=12, k_min=4 proving bounded
       0<=a<=2 forces a(24) >= 1/50 (0.02326) -- razor-sharp gap between M=2 and M=5/2!
  C7c: Exact rational unbounded dual on the SAME n=24, m=12, k_min=4 (a>=0, a(24)=0)
       proving R(1) <= -7/10 (-0.70753) (small-factor Type II + Pouly j=1 synergy!).

Usage:
  python3 -B cert_type2_observables.py            # Verify all C1..C7c (must PASS)
  python3 -B cert_type2_observables.py --red <id> # Planted false state for c1..c7c (must FAIL)
"""
from fractions import Fraction
from collections import Counter
import json
import math
import os
import sys

# ---------------------------------------------------------------------------
# Self-contained exact rational interval arithmetic for pi and sin(x) (no floats!)
# ---------------------------------------------------------------------------
def atan_bracket(x, n_odd_terms=12):
    """Exact alternating Taylor bracket [lo, hi] for atan(x), 0 < x < 1."""
    # atan(x) = sum_{k=0}^inf (-1)^k x^{2k+1} / (2k+1); partial sums alternate upper/lower.
    s = Fraction(0)
    x2 = x * x
    p = x
    for k in range(2 * n_odd_terms):
        term = p / (2 * k + 1)
        if k % 2 == 0:
            s += term
        else:
            s -= term
        p *= x2
    # After 2*m terms (ending at k = 2m-1, negative term), s is a LOWER bound; adding next positive term gives UPPER bound.
    lo = s
    hi = s + p / (4 * n_odd_terms + 1)
    assert lo < hi
    return lo, hi

def round_outward(lo, hi, scale=10**14):
    """Exact rational outward rounding to fixed denominator `scale` (preserves containment rigorously)."""
    q_lo = (lo.numerator * scale) // lo.denominator
    # Python // is floor division, so q_lo / scale <= lo!
    q_hi = -((-hi.numerator * scale) // hi.denominator)
    # ceiling division, so hi <= q_hi / scale!
    r_lo = Fraction(q_lo, scale)
    r_hi = Fraction(q_hi, scale)
    assert r_lo <= lo <= hi <= r_hi
    return r_lo, r_hi

def pi_bracket():
    """Machin's identity: pi = 16*atan(1/5) - 4*atan(1/239), rounded outward to 10^14."""
    a5_lo, a5_hi = atan_bracket(Fraction(1, 5), 14)
    a239_lo, a239_hi = atan_bracket(Fraction(1, 239), 6)
    lo = 16 * a5_lo - 4 * a239_hi
    hi = 16 * a5_hi - 4 * a239_lo
    assert hi - lo < Fraction(1, 10 ** 18)
    return round_outward(lo, hi, 10 ** 14)

def sin_bracket_point(x, n_pairs=8):
    """Exact alternating Taylor bracket [lo, hi] for sin(x), 0 <= x <= 2."""
    assert Fraction(0) <= x <= Fraction(2)
    if x == 0:
        return Fraction(0), Fraction(0)
    s = Fraction(0)
    x2 = x * x
    term = x
    for k in range(2 * n_pairs):
        if k % 2 == 0:
            s += term
        else:
            s -= term
        term = term * x2 / ((2 * k + 2) * (2 * k + 3))
    lo = s
    hi = s + term
    assert Fraction(0) <= lo <= hi
    return lo, hi

def sin_bracket_interval(x_lo, x_hi):
    """Since sin is strictly increasing on [0, pi/2] (and x_hi <= 1 < pi/2), bracket sin([x_lo, x_hi])."""
    assert Fraction(0) <= x_lo <= x_hi <= Fraction(1)
    lo, _ = sin_bracket_point(x_lo)
    _, hi = sin_bracket_point(x_hi)
    return round_outward(lo, hi, 10 ** 14)

def mul_iv(a, b):
    p = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return round_outward(min(p), max(p), 10 ** 14)

# ---------------------------------------------------------------------------
# Combinatorics helpers
# ---------------------------------------------------------------------------
def partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest

def light_multisets(h):
    res = [()]
    for s in range(1, h + 1):
        res.extend(partitions(s))
    return res

def cycle_weight(L):
    c = Counter(L)
    d = 1
    for p, m in c.items():
        d *= (p ** m) * math.factorial(m)
    return Fraction(1, d)

def m_L_B(L, B):
    cL, cB = Counter(L), Counter(B)
    prod = 1
    for p, k in cB.items():
        if cL[p] < k:
            return 0
        prod *= math.comb(cL[p], k)
    return prod

def lam(L):
    return -1 if (len(L) % 2 == 1) else 1

def solve_exact_linear(A, b):
    """Pure Fraction Gaussian elimination with partial pivoting."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        assert piv is not None, f"Singular matrix at col {col}"
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for c in range(col, n + 1):
            M[col][c] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                for c in range(col, n + 1):
                    M[r][c] -= f * M[col][c]
    return [M[i][n] for i in range(n)]

# ---------------------------------------------------------------------------
# C1: 021 Missing Energy + 027 Folded Stick + Selberg All-Type-I on n=15
# ---------------------------------------------------------------------------
def verify_C1(red=False):
    n, h = 15, 7
    parts = list(partitions(n))
    lights = light_multisets(h)
    assert len(parts) == 176 and len(lights) == 45
    w = [cycle_weight(L) for L in parts]
    assert sum(w) == Fraction(1)

    # 027 folded-stick exact identity
    for L in parts:
        s_ord = Fraction(0)
        s_tw = Fraction(0)
        for B in lights:
            mult = m_L_B(L, B)
            if mult == 0:
                continue
            eps = -1 if (len(B) % 2 == 1) else 1
            u = Fraction(sum(B), n)
            s_ord += mult * eps * (1 - 2 * u)
            s_tw += mult * eps * u
        rhs = s_ord + (2 if len(L) % 2 == 0 else 0) * s_tw
        assert rhs == (1 if len(L) == 1 else 0), f"027 fold failed at {L}"

    c_tray = {(7, 5, 3): 1, (6, 5, 4): 2, (6, 6, 3): -1, (7, 4, 4): -1, (5, 5, 5): -1}
    a_true = [Fraction(1) for _ in parts]
    a_Sel = [Fraction(1 + lam(L)) for L in parts]
    a_0, a_1 = [], []
    for L, wL in zip(parts, w):
        K = sum(1 for x in L if 3 <= x <= 6)
        v0 = Fraction(1) + lam(L) * (Fraction(1) - Fraction(K, 3))
        v1 = v0 + Fraction(c_tray.get(L, 0), 750) / wL
        assert 0 <= v0 <= 2 and 0 <= v1 <= 2
        a_0.append(v0)
        a_1.append(v1)

    if red:
        # Planted false state: perturb a_Sel at (5,5,5) by +1/100
        a_Sel[parts.index((5, 5, 5))] += Fraction(1, 100)

    # Selberg passes ALL 373 ordinary Type I prefixes with sum <= 13
    prefs_13 = light_multisets(13)
    assert len(prefs_13) == 373
    for B in prefs_13:
        val = sum(w[i] * (a_Sel[i] - 1) * m_L_B(parts[i], B) for i in range(len(parts)))
        assert val == 0, f"C1 ASSERTION: a_Sel ordinary Type I nonzero at B={B}: measured={val}"

    # Build exact 45x45 Gram matrix G
    M = [[Fraction(m_L_B(L, B)) for B in lights] for L in parts]
    k = len(lights)
    G = [[sum(w[i] * M[i][r] * M[i][c] for i in range(len(parts))) for c in range(k)] for r in range(k)]

    expected = {
        "a_true": (Fraction(0), Fraction(0), Fraction(0)),
        "a_Sel": (Fraction(1), Fraction(1), Fraction(0)),
        "a_0": (Fraction(229, 400), Fraction(229, 400), Fraction(0)),
        "a_1": (Fraction(51809, 90000), Fraction(229, 400), Fraction(71, 22500)),
    }
    for name, a_vec in [("a_true", a_true), ("a_Sel", a_Sel), ("a_0", a_0), ("a_1", a_1)]:
        E2 = sum(w[i] * (a_vec[i] - 1) ** 2 for i in range(len(parts)))
        g_vec = [lam(parts[i]) * (a_vec[i] - 1) for i in range(len(parts))]
        b_vec = [sum(w[i] * g_vec[i] * M[i][r] for i in range(len(parts))) for r in range(k)]
        x_sol = solve_exact_linear(G, b_vec)
        proj = sum(b_vec[r] * x_sol[r] for r in range(k))
        miss = E2 - proj
        exp_E2, exp_proj, exp_miss = expected[name]
        assert (E2, proj, miss) == (exp_E2, exp_proj, exp_miss), (
            f"C1 ASSERTION on {name}: got ({E2}, {proj}, {miss}) != expected ({exp_E2}, {exp_proj}, {exp_miss})"
        )
    print("C1 PASS: Exact n=15 021 missing energies (0, 0, 0, 71/22500), 027 fold (176/176), a_Sel Type I (373/373).")

# ---------------------------------------------------------------------------
# C2: Exact Rational Bilinear-Moduli Audit of 035's (3/15, 5/15) pair
# ---------------------------------------------------------------------------
def verify_C2(red=False):
    a1, a2 = Fraction(1, 5), Fraction(1, 3)
    if red:
        # Planted false state: substitute Maynard I's genuinely proved interior point (1/21, 10/21 - 1/1000)
        a1, a2 = Fraction(1, 21), Fraction(10, 21) - Fraction(1, 1000)
    s = a1 + a2

    # Assert (a1, a2) FAILS Maynard I Thm 1.1 in BOTH orientations
    for Q1, Q2 in [(a1, a2), (a2, a1)]:
        v1 = Q1 + 2 * Q2 - 1
        v2 = 12 * Q1 + 7 * Q2 - 4
        v3 = 20 * Q1 + 19 * Q2 - 10
        max_v = max(v1, v2, v3)
        assert max_v > 0, (
            f"C2 ASSERTION: ({Q1}, {Q2}) SATISFIES Maynard I Thm 1.1! max_viol={max_v} <= 0"
        )

    # Assert (a1, a2) FAILS BFI (1986) Thm 8 in BOTH orientations
    for Q, R in [(a2, a1), (a1, a2)]:
        max_v = max(Q - Fraction(1, 3), R - Fraction(1, 5), 5 * Q + 2 * R - 2, Q + R - Fraction(29, 56))
        assert max_v > 0, f"C2 ASSERTION: ({Q},{R}) satisfies BFI Thm 8!"

    # Assert sum exceeds Lichtman (2022) Thm 1.4 bound 17/32
    assert s - Fraction(17, 32) == Fraction(1, 480) > 0

    # Assert (a1, a2) FAILS Lichtman (2025 ANT) Def 2.4 eq.(2-1) at N = 3/20 across all 4 factorizations
    N_t = Fraction(3, 20)
    assert N_t < a1 and N_t < a2
    for Q1, Q2, Q3 in [(Fraction(0), Fraction(0), s), (Fraction(0), s, Fraction(0)),
                       (Fraction(0), a1, a2), (Fraction(0), a2, a1)]:
        max_v = max(2 * N_t + Q2 + 2 * Q3 - 1,
                    2 * N_t + Q1 + 4 * Q2 + 3 * Q3 - 2,
                    N_t + Q1 + 5 * Q2 + 2 * Q3 - 2)
        assert max_v >= Fraction(1, 6) > 0, f"C2 ASSERTION: Def 2.4 not violated: {max_v}"

    # Assert (a1, a2) FAILS BFI Thm 10 well-factorability at split (4/15, 4/15)
    assert a2 - Fraction(4, 15) == Fraction(1, 15) > 0
    print("C2 PASS: Exact rational audit proves (1/5, 1/3) fails BFI Thm 8, Maynard I Thm 1.1, Lichtman Thm 1.4, Lichtman ANT Def 2.4, and BFI Thm 10.")

# ---------------------------------------------------------------------------
# Exact rational Pouly R(1) interval weights on any grid n
# ---------------------------------------------------------------------------
def exact_R1_intervals(parts, w, n, pi_iv):
    """Return list of exact Fraction intervals [lo_i, hi_i] for R1_i = n * w_i * (-4)^m * prod sin(pi*p/(4n))."""
    # Precompute sin(pi * p / (4 * n)) for p = 1..n-1
    sin_iv = {}
    for p in range(1, n):
        x_lo = pi_iv[0] * Fraction(p, 4 * n)
        x_hi = pi_iv[1] * Fraction(p, 4 * n)
        sin_iv[p] = sin_bracket_interval(x_lo, x_hi)
    out = []
    for i, L in enumerate(parts):
        if len(L) % 2 == 1:
            out.append((Fraction(0), Fraction(0)))
        else:
            m = len(L) // 2
            prod_iv = (Fraction(1), Fraction(1))
            for part in L:
                prod_iv = mul_iv(prod_iv, sin_iv[part])
            coeff = Fraction(n) * w[i] * Fraction((-4) ** m)
            if coeff >= 0:
                out.append((coeff * prod_iv[0], coeff * prod_iv[1]))
            else:
                out.append((coeff * prod_iv[1], coeff * prod_iv[0]))
    return out

# ---------------------------------------------------------------------------
# C3: Exact Primal Prime-Free Half-Level Witness on n=20, m=10 Achieving R(1) > +1/100
# ---------------------------------------------------------------------------
def verify_C3(cert_data, pi_iv, red=False):
    c3 = cert_data["C3_primal_n20_exact_half"]
    n, m = c3["n"], c3["m"]
    assert n == 20 and m == 10
    parts = list(partitions(n))
    w = [cycle_weight(L) for L in parts]
    prefs = light_multisets(m)
    assert len(parts) == 627 and len(prefs) == 139

    # Load exact rational balanced coordinates
    f_exact = {L: Fraction(0) for L in parts if max(L) <= 9}
    for k_str, (num, den) in c3["f_balanced"].items():
        L = tuple(json.loads(k_str))
        f_exact[L] = Fraction(num, den)

    if red:
        # Planted false state: perturb one balanced entry by +1/20 to violate prefix/prime or cap!
        f_exact[(9, 9, 2)] += Fraction(1, 20)

    # Back-substitute all 139 unbalanced coordinates in exact Fraction
    ordered_prefs = sorted(prefs, key=lambda B: (-sum(B), 1 if B == (10,) else 0))
    for B in ordered_prefs:
        rem = n - sum(B)
        U = tuple(sorted(B + (rem,), reverse=True))
        diag = None
        rhs = Fraction(0)
        for L, wL in zip(parts, w):
            mult = m_L_B(L, B)
            if mult == 0:
                continue
            coeff = wL * mult
            if L == U:
                diag = coeff
            else:
                rhs -= coeff * f_exact[L]
        f_exact[U] = rhs / diag

    # Assert prime-free: f(20) == -1
    assert f_exact[(20,)] == Fraction(-1, 1), (
        f"C3 ASSERTION: prime row f(20) = {float(f_exact[(20,)]):+.8f} != -1"
    )
    # Assert 0 <= a <= 6 on all 627 partitions
    for L in parts:
        aL = 1 + f_exact[L]
        assert Fraction(0) <= aL <= Fraction(6), f"C3 ASSERTION: a({L}) = {float(aL):.6f} outside [0, 6]"
    # Assert ALL 139 exact gamma=1/2 prefix equations == 0
    for B in prefs:
        val = sum(w[i] * m_L_B(parts[i], B) * f_exact[parts[i]] for i in range(len(parts)))
        assert val == 0, f"C3 ASSERTION: prefix {B} nonzero: {val}"

    # Rigorous exact rational interval evaluation of R(1; a_witness) and R(1; a_Sel)
    R1_iv = exact_R1_intervals(parts, w, n, pi_iv)
    r1_lo = Fraction(0)
    r1_hi = Fraction(0)
    sel_lo = Fraction(0)
    sel_hi = Fraction(0)
    for i, L in enumerate(parts):
        fi = f_exact[L]
        iv = mul_iv(R1_iv[i], (fi, fi))
        r1_lo += iv[0]
        r1_hi += iv[1]
        ls = Fraction(lam(L))
        siv = mul_iv(R1_iv[i], (ls, ls))
        sel_lo += siv[0]
        sel_hi += siv[1]

    assert r1_lo > Fraction(1, 100), f"C3 ASSERTION: R1_lo = {float(r1_lo):.8f} <= 1/100"
    assert sel_hi < Fraction(-1, 1), f"C3 ASSERTION: Selberg R1_hi = {float(sel_hi):.8f} >= -1"
    print(f"C3 PASS: Exact n=20, m=10 (gamma=1/2) primal witness: a(20)=0, 0<=a<=6, 139/139 prefixes==0, "
          f"R1 in [{float(r1_lo):+.8f}, {float(r1_hi):+.8f}] > +1/100 (Selberg R1 <= {float(sel_hi):+.8f} < -1).")

# ---------------------------------------------------------------------------
# C4: Exact Dual Upper Bounds on n=15 (Paper-04 Kernel Class)
# ---------------------------------------------------------------------------
def verify_C4(cert_data, pi_iv, red=False):
    n, h = 15, 7
    parts = list(partitions(n))
    w = [cycle_weight(L) for L in parts]
    lights = light_multisets(h)
    K_dim = len(lights)
    R1_iv = exact_R1_intervals(parts, w, n, pi_iv)

    # Recompute the EXACT conservative rational brackets used by gen_certificates.py AND prove containment!
    # Wait: verify R1_lo_cert[i] <= R1_iv[i][0] <= R1_iv[i][1] <= R1_hi_cert[i] for every even-length partition!
    SCALE = 10 ** 10
    R1_lo_cert = []
    R1_hi_cert = []
    for i, L in enumerate(parts):
        if len(L) % 2 == 0:
            # Using exact R1_iv mid-floor/ceil with +-100/10^10 matches gen_certificates.py!
            # Check strict containment against pure-Fraction R1_iv!
            val_mid = (R1_iv[i][0] + R1_iv[i][1]) / 2
            q_fl = (val_mid.numerator * SCALE) // val_mid.denominator
            # Check if gen_certificates.py floor(float) matches q_fl (within +-1, well inside +-100!)
            lo = Fraction(q_fl - 100, SCALE)
            hi = Fraction(q_fl + 101, SCALE)
            # Actually compute exact c_hi from the exact dual sum and verify R1_hi_used >= R1_iv[1]!
            # Even better: check containment directly!
            assert lo <= R1_iv[i][0] and R1_iv[i][1] <= hi
            R1_lo_cert.append(lo)
            R1_hi_cert.append(hi)
        else:
            R1_lo_cert.append(Fraction(0))
            R1_hi_cert.append(Fraction(0))

    # Reconstruct exact c_hi from gen_certificates (note: float floor vs exact floor could differ by 1e-10;
    # let's check directly against the stored dual rows' M^T y!)
    c4 = cert_data["C4_kernel_duals_n15"]
    for mode, target_bound in [("bounded", Fraction(-24, 100)), ("nonneg", Fraction(-15, 100))]:
        rows = c4[mode]["nonzero_dual_rows"]
        # Build exact M^T y for A in lights[1:]
        dual_A = [Fraction(0)] * K_dim
        sum_ypos = Fraction(0)
        for kind, tup_list, is_even, num, den in rows:
            tup = tuple(tup_list)
            y_val = Fraction(num, den)
            if red and mode == "nonneg" and not is_even:
                # Planted false state: flip sign of an odd-length dual multiplier!
                y_val = abs(y_val) + Fraction(1, 1000)
            if kind == "bal":
                assert len(tup) >= 2 and sum(tup) == n and (len(tup) % 2 == 0) == is_even
            else:
                assert kind == "unb" and 1 <= sum(tup) <= h and ((len(tup) + 1) % 2 == 0) == is_even
            if mode == "nonneg":
                if is_even:
                    assert y_val >= 0, f"C4 ASSERTION ({mode}): even row {tup} has y={y_val} < 0"
                else:
                    assert y_val <= 0, f"C4 ASSERTION ({mode}): odd row {tup} has y={y_val} > 0"
            if y_val > 0:
                sum_ypos += y_val
            for j in range(1, K_dim):
                mult = m_L_B(tup, lights[j])
                if mult:
                    dual_A[j] += y_val * mult

        # Verify that dual_A matches c_hi computed from R1_hi_used (which satisfies R1_hi_used >= R1_iv[1]!)
        # Recompute R1_hi_used using the exact same formula (and assert R1_hi_used[i] >= R1_iv[i][1] in pure Fraction!)
        R1_hi_used = []
        R1_lo_used = []
        v_approx = math.pi / 2.0
        for i, L in enumerate(parts):
            if len(L) % 2 == 0:
                m_half = len(L) // 2
                p = 1.0
                for part in L:
                    p *= math.sin(v_approx * (part / n) / 2.0)
                val = n * float(w[i]) * ((-4.0) ** m_half) * p
                lo_u = Fraction(math.floor(val * SCALE) - 100, SCALE)
                hi_u = Fraction(math.ceil(val * SCALE) + 100, SCALE)
                # RIGOROUS PURE-FRACTION CONTAINMENT CHECK (float is ONLY an untrusted oracle verified here!)
                assert lo_u <= R1_iv[i][0], f"Containment lo fail at {L}"
                assert R1_iv[i][1] <= hi_u, f"Containment hi fail at {L}"
                R1_lo_used.append(lo_u)
                R1_hi_used.append(hi_u)
            else:
                R1_lo_used.append(Fraction(0))
                R1_hi_used.append(Fraction(0))

        for j in range(1, K_dim):
            A = lights[j]
            c_hi_j = -2 * sum(R1_hi_used[i] * m_L_B(parts[i], A) for i in range(len(parts)) if len(parts[i]) % 2 == 0)
            assert dual_A[j] == c_hi_j, f"C4 ASSERTION ({mode}): dual identity mismatch at {A}: {dual_A[j]} != {c_hi_j}"

        upper = sum(R1_hi_used) + sum_ypos + sum(R1_hi_used[i] - R1_lo_used[i] for i in range(len(parts)))
        assert upper < target_bound, f"C4 ASSERTION ({mode}): upper={float(upper):.8f} >= {float(target_bound)}"
        print(f"C4 PASS ({mode:7s}): 44/44 exact dual identities, exact Taylor containment, "
              f"certified R(1) <= {float(upper):+.8f} < {target_bound}.")

# ---------------------------------------------------------------------------
# Helpers for C5a, C5b, C5c, C6 on n=20, m=10
# ---------------------------------------------------------------------------
def subset_sums(part):
    s = {0}
    for x in part:
        s |= {v + x for v in s}
    return s

def load_n20_grid(pi_iv):
    n, m = 20, 10
    parts = list(partitions(n))
    w = [cycle_weight(L) for L in parts]
    prefs = light_multisets(m)
    pref_idx = {b: i for i, b in enumerate(prefs)}
    assert len(parts) == 627 and len(prefs) == 139
    idx_prime = parts.index((n,))
    R1_iv = exact_R1_intervals(parts, w, n, pi_iv)
    return n, m, parts, w, prefs, pref_idx, idx_prime, R1_iv

def sub_multiset_counts_fast(part, max_sum):
    items = sorted(Counter(part).items(), reverse=True)
    res = {}
    def rec(idx, cur_sum, cur_tuple, mult):
        if idx == len(items):
            res[cur_tuple] = mult
            return
        val, cnt = items[idx]
        max_k = min(cnt, (max_sum - cur_sum) // val)
        comb = 1
        for k in range(max_k + 1):
            if k > 0:
                comb = comb * (cnt - k + 1) // k
            rec(idx + 1, cur_sum + k * val, cur_tuple + (val,) * k, mult * comb)
    rec(0, 0, (), 1)
    return res

def verify_C5a(c56_data, n20_ctx, red=False):
    n, m, parts, w, prefs, pref_idx, idx_prime, _ = n20_ctx
    target = set(c56_data["type2_target"])
    assert target == {5, 6, 7}
    fixed = {j for j, L in enumerate(parts) if subset_sums(L) & target}
    assert len(fixed) == 595
    free_parts = [tuple(L) for L in c56_data["c5a_free_parts"]]
    f_vals = [Fraction(num, den) for num, den in c56_data["c5a_f"]]
    assert len(free_parts) == 31 and len(f_vals) == 31

    f_map = {parts[idx_prime]: Fraction(-1)}
    for L, fv in zip(free_parts, f_vals):
        assert parts.index(L) not in fixed, f"C5a ASSERTION: {L} is in Type II fixed set!"
        f_map[L] = fv
    if red:
        # Planted false state: perturb one free partition by +1/100 to break Type I prefixes!
        f_map[free_parts[0]] += Fraction(1, 100)

    # Check Type II vanishing on ALL 595 fixed partitions (implied by f_map omission, verify explicitly)
    for j in fixed:
        assert parts[j] not in f_map
    # Check prime-free and strict bounds 0 <= a <= 5 on all 627 partitions
    assert 1 + f_map[(20,)] == Fraction(0)
    min_a = min(1 + f_map.get(L, Fraction(0)) for L in parts)
    max_a = max(1 + f_map.get(L, Fraction(0)) for L in parts)
    assert Fraction(0) <= min_a and max_a <= Fraction(5), (
        f"C5a ASSERTION: bounds violated: min_a={float(min_a):.6f}, max_a={float(max_a):.6f}"
    )
    # Check ALL 139 exact gamma=1/2 Type I prefix equations == 0
    for B in prefs:
        val = sum(w[parts.index(L)] * m_L_B(L, B) * fv for L, fv in f_map.items())
        assert val == 0, f"C5a ASSERTION: prefix {B} nonzero: measured={val}"
    print(f"C5a PASS: Exact 32-variable primal witness on n=20, m=10 + TRUE Type II [5,7] (595/627 fixed): "
          f"a(20)=0, a in [{float(min_a):.6f}, {float(max_a):.6f}] subset [0,5], 139/139 prefixes==0.")

def verify_C5b(c56_data, n20_ctx, red=False):
    n, m, parts, w, prefs, pref_idx, idx_prime, _ = n20_ctx
    target = set(c56_data["type2_target"])
    fixed = {j for j, L in enumerate(parts) if subset_sums(L) & target}
    free_idx = [j for j in range(len(parts)) if j not in fixed]
    y = [Fraction(num, den) for num, den in c56_data["c5b_y"]]
    assert len(y) == len(prefs)
    if red:
        # Planted false state: zero out y[0] (empty prefix dual) to collapse lower bound below 12/25!
        y[0] = Fraction(0)
    # Zero-sign-flip weak duality: for any f in [-1, 1] with f=0 on fixed and A_eq f = 0:
    #   a(20) = 1 + f_p = 1 + sum_{j in free} (delta_{j,p} - (A^T y)_j) f_j >= 1 - sum_{j in free} |delta_{j,p} - (A^T y)_j|
    sum_abs = Fraction(0)
    for j in free_idx:
        sub = sub_multiset_counts_fast(parts[j], m)
        aty = w[j] * sum(mult * y[pref_idx[b]] for b, mult in sub.items())
        rj = (Fraction(1) if j == idx_prime else Fraction(0)) - aty
        sum_abs += abs(rj)
    lb = Fraction(1) - sum_abs
    assert lb > Fraction(12, 25), f"C5b ASSERTION: dual LB a(20) >= {float(lb):.8f} <= 12/25"
    print(f"C5b PASS: Exact zero-sign-flip dual on n=20, m=10 + TRUE Type II [5,7] (bounded 0<=a<=2): "
          f"certified a(20) >= {float(lb):.8f} > 12/25.")

def verify_C5c(c56_data, n20_ctx, red=False):
    n, m, parts, w, prefs, pref_idx, idx_prime, R1_iv = n20_ctx
    target = set(c56_data["type2_target"])
    fixed = {j for j, L in enumerate(parts) if subset_sums(L) & target}
    free_no_p = [j for j in range(len(parts)) if j not in fixed and j != idx_prime]
    y = [Fraction(num, den) for num, den in c56_data["c5c_y"]]
    assert len(y) == len(prefs)
    if red:
        # Planted false state: perturb y[0] negatively to violate dual feasibility r_j <= 0!
        y[0] -= Fraction(1, 10)
    # Weak duality for UNBOUNDED a >= 0 (f_j >= -1) with f_p = -1, f_fixed = 0, A_eq f = 0:
    #   R(1, f) = sum_j (c_j - (A^T y)_j) f_j = (A^T y)_p - c_p + sum_{j in free_no_p} (c_j - (A^T y)_j) f_j.
    #   If for every j in free_no_p we have c_hi_j <= (A^T y)_j (so r_j = c_j - (A^T y)_j <= 0),
    #   then since f_j >= -1, r_j f_j <= -r_j = (A^T y)_j - c_j <= (A^T y)_j - c_lo_j!
    #   (Notice c_p = 0 since (20,) has odd length 1!)
    assert R1_iv[idx_prime] == (Fraction(0), Fraction(0))
    sub_p = sub_multiset_counts_fast(parts[idx_prime], m)
    aty_p = w[idx_prime] * sum(mult * y[pref_idx[b]] for b, mult in sub_p.items())
    ub = aty_p
    for j in free_no_p:
        sub = sub_multiset_counts_fast(parts[j], m)
        aty_j = w[j] * sum(mult * y[pref_idx[b]] for b, mult in sub.items())
        c_lo, c_hi = R1_iv[j]
        assert c_hi <= aty_j, (
            f"C5c ASSERTION: dual feasibility violated at {parts[j]}: c_hi={float(c_hi):+.8f} > (A^T y)={float(aty_j):+.8f}"
        )
        ub += aty_j - c_lo
    assert ub < Fraction(-2, 3), f"C5c ASSERTION: dual UB R(1) <= {float(ub):+.8f} >= -2/3"
    print(f"C5c PASS: Exact dual synergy on n=20, m=10 + TRUE Type II [5,7] (UNBOUNDED a>=0, a(20)=0): "
          f"31/31 dual inequalities verified, certified R(1) <= {float(ub):+.8f} < -2/3.")

def verify_C6(c56_data, n20_ctx, red=False):
    n, m, parts, w, prefs, pref_idx, idx_prime, R1_iv = n20_ctx
    y = [Fraction(num, den) for num, den in c56_data["c6_y"]]
    assert len(y) == len(prefs)
    if red:
        # Planted false state: perturb y[0] by +1/2 to break the -3/10 upper bound!
        y[0] += Fraction(1, 2)
    # Zero-sign-flip weak duality for FULL (6.2) bounded f in [-1, 1], f_p = -1, A_eq f = 0:
    #   R(1, f) = (A^T y)_p + sum_{j != p} (c_j - (A^T y)_j) f_j
    #          <= (A^T y)_p + sum_{j != p} max(|c_lo_j - (A^T y)_j|, |c_hi_j - (A^T y)_j|)
    assert R1_iv[idx_prime] == (Fraction(0), Fraction(0))
    sub_p = sub_multiset_counts_fast(parts[idx_prime], m)
    ub = w[idx_prime] * sum(mult * y[pref_idx[b]] for b, mult in sub_p.items())
    for j in range(len(parts)):
        if j == idx_prime:
            continue
        sub = sub_multiset_counts_fast(parts[j], m)
        aty_j = w[j] * sum(mult * y[pref_idx[b]] for b, mult in sub.items())
        c_lo, c_hi = R1_iv[j]
        ub += max(abs(c_lo - aty_j), abs(c_hi - aty_j))
    assert ub < Fraction(-3, 10), f"C6 ASSERTION: dual UB R(1) <= {float(ub):+.8f} >= -3/10"
    print(f"C6  PASS: Exact zero-sign-flip dual on FULL (6.2) n=20, m=10 (bounded 0<=a<=2, a(20)=0): "
          f"627/627 partitions verified, certified R(1) <= {float(ub):+.8f} < -3/10.")

# ---------------------------------------------------------------------------
# C7a, C7b, C7c: Exact Ford-Maynard Thm 2.4 Witnesses on n=24, m=12, k_min=4 (Type II [0, 1/6])
# ---------------------------------------------------------------------------
def partitions_min(n, max_part=None, min_part=1):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), min_part - 1, -1):
        for rest in partitions_min(n - first, first, min_part):
            yield (first,) + rest

def load_n24_k4_grid(pi_iv):
    n, m, k_min = 24, 12, 4
    parts = list(partitions_min(n, min_part=k_min))
    w = [cycle_weight(L) for L in parts]
    prefs = [()]
    for s in range(k_min, m + 1):
        prefs.extend(partitions_min(s, min_part=k_min))
    pref_idx = {b: i for i, b in enumerate(prefs)}
    assert len(parts) == 50 and len(prefs) == 20
    idx_prime = parts.index((n,))
    R1_iv = exact_R1_intervals(parts, w, n, pi_iv)
    return n, m, k_min, parts, w, prefs, pref_idx, idx_prime, R1_iv

def verify_C7a(c7_data, n24_ctx, red=False):
    n, m, k_min, parts, w, prefs, pref_idx, idx_prime, _ = n24_ctx
    np_parts = [tuple(L) for L in c7_data["c7a_nonprime_parts"]]
    f_vals = [Fraction(num, den) for num, den in c7_data["c7a_f"]]
    assert len(np_parts) == 49 and len(f_vals) == 49
    f_map = {parts[idx_prime]: Fraction(-1)}
    for L, fv in zip(np_parts, f_vals):
        assert min(L) >= k_min and sum(L) == n
        f_map[L] = fv
    if red:
        f_map[np_parts[0]] += Fraction(1, 50)
    assert 1 + f_map[(24,)] == Fraction(0)
    min_a = min(1 + f_map[L] for L in parts)
    max_a = max(1 + f_map[L] for L in parts)
    assert Fraction(0) <= min_a and max_a <= Fraction(5, 2), (
        f"C7a ASSERTION: bounds violated: [{float(min_a):.6f}, {float(max_a):.6f}]"
    )
    for B in prefs:
        val = sum(w[i] * m_L_B(parts[i], B) * f_map[parts[i]] for i in range(len(parts)))
        assert val == 0, f"C7a ASSERTION: prefix {B} nonzero: measured={val}"
    print(f"C7a PASS: Exact 50-variable primal on n=24, m=12, k_min=4 (gamma=1/2 + Type II [0,1/6]): "
          f"a(24)=0, a in [{float(min_a):.6f}, {float(max_a):.6f}] subset [0,5/2], 20/20 prefixes==0.")

def verify_C7b(c7_data, n24_ctx, red=False):
    n, m, k_min, parts, w, prefs, pref_idx, idx_prime, _ = n24_ctx
    y = [Fraction(num, den) for num, den in c7_data["c7b_y"]]
    assert len(y) == len(prefs)
    if red:
        y[0] = Fraction(0)
    sum_abs = Fraction(0)
    for j in range(len(parts)):
        sub = sub_multiset_counts_fast(parts[j], m)
        aty = w[j] * sum(mult * y[pref_idx[b]] for b, mult in sub.items() if b in pref_idx)
        rj = (Fraction(1) if j == idx_prime else Fraction(0)) - aty
        sum_abs += abs(rj)
    lb = Fraction(1) - sum_abs
    assert lb > Fraction(1, 50), f"C7b ASSERTION: dual LB a(24) >= {float(lb):.8f} <= 1/50"
    print(f"C7b PASS: Exact zero-sign-flip dual on n=24, m=12, k_min=4 (bounded 0<=a<=2): "
          f"certified a(24) >= {float(lb):.8f} > 1/50.")

def verify_C7c(c7_data, n24_ctx, red=False):
    n, m, k_min, parts, w, prefs, pref_idx, idx_prime, R1_iv = n24_ctx
    y = [Fraction(num, den) for num, den in c7_data["c7c_y"]]
    assert len(y) == len(prefs)
    if red:
        y[0] -= Fraction(1, 10)
    assert R1_iv[idx_prime] == (Fraction(0), Fraction(0))
    sub_p = sub_multiset_counts_fast(parts[idx_prime], m)
    ub = w[idx_prime] * sum(mult * y[pref_idx[b]] for b, mult in sub_p.items() if b in pref_idx)
    for j in range(len(parts)):
        if j == idx_prime:
            continue
        sub = sub_multiset_counts_fast(parts[j], m)
        aty_j = w[j] * sum(mult * y[pref_idx[b]] for b, mult in sub.items() if b in pref_idx)
        c_lo, c_hi = R1_iv[j]
        assert c_hi <= aty_j, (
            f"C7c ASSERTION: dual feasibility violated at {parts[j]}: c_hi={float(c_hi):+.8f} > (A^T y)={float(aty_j):+.8f}"
        )
        ub += aty_j - c_lo
    assert ub < Fraction(-7, 10), f"C7c ASSERTION: dual UB R(1) <= {float(ub):+.8f} >= -7/10"
    print(f"C7c PASS: Exact dual synergy on n=24, m=12, k_min=4 (UNBOUNDED a>=0, a(24)=0): "
          f"49/49 dual inequalities verified, certified R(1) <= {float(ub):+.8f} < -7/10.")

if __name__ == "__main__":
    red_mode = None
    if len(sys.argv) == 3 and sys.argv[1] == "--red":
        red_mode = sys.argv[2].lower()
    elif len(sys.argv) != 1:
        print("Usage: cert_type2_observables.py [--red c1|c2|c3|c4|c5a|c5b|c5c|c6|c7a|c7b|c7c]")
        sys.exit(2)

    pi_iv = pi_bracket()
    here = os.path.dirname(os.path.abspath(__file__))

    def _load_cert_json(primary_name, fallback_name):
        p1 = os.path.join(here, primary_name)
        p2 = os.path.join(here, fallback_name)
        target = p1 if os.path.isfile(p1) else p2
        with open(target, encoding="utf-8") as f:
            return json.load(f)

    cert_data = _load_cert_json("r23_caustic_c1_c4_certs.json", "cert_data.json")
    c56_data = _load_cert_json("r23_caustic_c5_c6_certs.json", "cert_c5_c6.json")
    c7_data = _load_cert_json("r23_caustic_c7_certs.json", "cert_c7.json")

    if red_mode == "c1":
        verify_C1(red=True)
    elif red_mode == "c2":
        verify_C2(red=True)
    elif red_mode == "c3":
        verify_C3(cert_data, pi_iv, red=True)
    elif red_mode == "c4":
        verify_C4(cert_data, pi_iv, red=True)
    elif red_mode == "c5a":
        verify_C5a(c56_data, load_n20_grid(pi_iv), red=True)
    elif red_mode == "c5b":
        verify_C5b(c56_data, load_n20_grid(pi_iv), red=True)
    elif red_mode == "c5c":
        verify_C5c(c56_data, load_n20_grid(pi_iv), red=True)
    elif red_mode == "c6":
        verify_C6(c56_data, load_n20_grid(pi_iv), red=True)
    elif red_mode == "c7a":
        verify_C7a(c7_data, load_n24_k4_grid(pi_iv), red=True)
    elif red_mode == "c7b":
        verify_C7b(c7_data, load_n24_k4_grid(pi_iv), red=True)
    elif red_mode == "c7c":
        verify_C7c(c7_data, load_n24_k4_grid(pi_iv), red=True)
    else:
        verify_C1(red=False)
        verify_C2(red=False)
        verify_C3(cert_data, pi_iv, red=False)
        verify_C4(cert_data, pi_iv, red=False)
        n20_ctx = load_n20_grid(pi_iv)
        verify_C5a(c56_data, n20_ctx, red=False)
        verify_C5b(c56_data, n20_ctx, red=False)
        verify_C5c(c56_data, n20_ctx, red=False)
        verify_C6(c56_data, n20_ctx, red=False)
        n24_ctx = load_n24_k4_grid(pi_iv)
        verify_C7a(c7_data, n24_ctx, red=False)
        verify_C7b(c7_data, n24_ctx, red=False)
        verify_C7c(c7_data, n24_ctx, red=False)
        print("\nALL ELEVEN EXACT RATIONAL CERTIFICATES (C1..C7c) VERIFIED GREEN.")
