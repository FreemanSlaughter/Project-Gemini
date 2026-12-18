"""Zero-float pure-integer/Fraction continuum certificate for the 5-Denominator
Depth-<=2 Bounded-Density Prime Inequality (Phi_5):
  Phi_5(L) = 4 - lambda(L) - 3*n_A(L) - n_B(L) + p_AA(L) - p_AB(L)
           = 4 - lambda(L) - 3*H_1(L) + H_2(L) + 2*(n_B(L) - p_AB(L))
with A = (0, 1/3] and B = (1/3, 1/2) (note p_BB == 0 identically).

Pointwise all-k theorem (1-line binomial proof, zero t-restriction):
  - k = 1: Phi_5 = 5.
  - k = 2: Phi_5 = 0 if x_2 <= 1/3, and Phi_5 = +2 if x_2 in (1/3, 1/2) (exact ref mass log 2).
  - k = 3, 4, 5, 6: Phi_5(L) <= 0 for EVERY positive list L (zero cap needed!).
  - k >= 7: Phi_5(L) <= C(k, 2) - 3*k + 4 - (-1)^k, with exact simplex volume upper bound
            b_k(t) < t * (t - k)^{k-1} / (k! * (k-1)!).

Thus for EVERY nonnegative rough-sector density a(L) >= 0 on {min L > 1/t} matching total mass,
E[lambda] = 0, and depth-<=2 visible counts (n_A, n_B, p_AA, p_AB), and obeying a(L) <= M ONLY on
balanced semiprimes (k = 2, x_2 in (1/3, 1/2)) and on k >= 7:
  5*P(t) >= 4*M(t) - 3*n_A(t) - n_B(t) + p_AA(t) - p_AB(t)
            - M * (2*log(2) + sum_{k=7}^{floor(t)} (C(k,2) - 3*k + 4 - (-1)^k) * b_k(t)).

Replay:
  python3 -I r24_phi5_continuum_verify.py [r24_phi5_continuum.json]
  python3 -I r24_phi5_continuum_verify.py --red <arm>
"""
from fractions import Fraction
import json
import math
import sys
from pathlib import Path

assert __debug__

SCALE = 10 ** 12
G_GRID = 3600    # 1D mesh du = 1/3600 (multiple of 60 => exact t, t/2, t/3 for all tenths!)
D2_GRID = 300    # 2D mesh du = 1/300 (multiple of 60, divides G_GRID with STEP2 = 12 exact!)
STEP2 = G_GRID // D2_GRID  # = 12 exact
T_MAX_INT = 11


def rat(x):
    return {"num": str(x.numerator), "den": str(x.denominator)}


def fmt_dec(x, places=6):
    """Pure-integer signed decimal truncation of Fraction x (zero floats)."""
    neg = x < 0
    ax = -x if neg else x
    scaled = (ax.numerator * (10 ** places)) // ax.denominator
    whole, frac = divmod(scaled, 10 ** places)
    sign = "-" if neg else "+"
    return f"{sign}{whole}.{frac:0{places}d}"


def cdiv(a, b):
    """Exact ceiling division for integers with b > 0."""
    return (a + b - 1) // b


def log2_bracket(terms=14):
    """Exact pure-Fraction bracket [lo, hi] for log(2) = 2 * sum_{j>=0} 1/((2j+1)*3^{2j+1})."""
    s = Fraction(0)
    p3 = 3
    for j in range(terms):
        s += Fraction(2, (2 * j + 1) * p3)
        p3 *= 9
    # Tail bounded above by (next term) * (1 / (1 - 1/9)) = next_term * 9/8
    rem_ub = Fraction(2, (2 * terms + 1) * p3) * Fraction(9, 8)
    return s, s + rem_ub


def verify_pointwise_all_k():
    """Verify the 1-line binomial bound on Phi_5 for every k >= 1."""
    # k = 1:
    assert 4 - (-1) == 5
    # k = 2:
    assert 4 - 1 - 3 * 1 - 0 == 0   # x_2 <= 1/3
    assert 4 - 1 - 3 * 0 - 1 == 2   # x_2 in (1/3, 1/2)
    # k = 3..6: EVERY list has Phi_5 <= 0!
    for k in range(3, 7):
        lam = 1 if (k % 2 == 0) else -1
        # Case 1: x_1 > 1/2 => b in {0, 1}, a = k - 1 - b, p_AA = C(a,2), p_AB = a*b
        for b in (0, 1):
            a = k - 1 - b
            val = 4 - lam - 3 * a - b + a * (a - 1) // 2 - a * b
            assert val <= 0, f"Case 1 failed at k={k}, b={b}: {val}"
        # Case 2: x_1 < 1/2 => b in {0, 1, 2}, a = k - b, p_AA <= C(a,2), p_AB >= 0
        for b in (0, 1, 2):
            a = k - b
            if a <= 0:
                continue
            ub = 4 - lam - 3 * a - b + a * (a - 1) // 2
            assert ub <= 0, f"Case 2 failed at k={k}, b={b}: {ub}"
    # k >= 7: check max over both cases equals C(k,2) - 3*k + 4 - (-1)^k (attained at Case 2, b = 0)
    for k in range(7, 25):
        lam = 1 if (k % 2 == 0) else -1
        ck = k * (k - 1) // 2 - 3 * k + 4 - lam
        assert ck > 0
        for b in (0, 1):
            a = k - 1 - b
            assert 4 - lam - 3 * a - b + a * (a - 1) // 2 - a * b <= ck
        for b in (0, 1, 2):
            a = k - b
            assert 4 - lam - 3 * a - b + a * (a - 1) // 2 <= ck


def build_bk_brackets():
    """Build exact integer lower/upper arrays b_lo[k][i], b_hi[k][i] (scaled by SCALE)
    for b_k(i / G_GRID), i = 0 .. T_MAX_INT * G_GRID, k = 1 .. T_MAX_INT - 1."""
    N = T_MAX_INT * G_GRID
    b_lo = {}
    b_hi = {}
    b_lo[1] = [0] * (N + 1)
    b_hi[1] = [0] * (N + 1)
    for i in range(G_GRID, N + 1):
        b_lo[1][i] = SCALE
        b_hi[1][i] = SCALE

    for k in range(2, T_MAX_INT):
        lo = [0] * (N + 1)
        hi = [0] * (N + 1)
        start = k * G_GRID
        for i in range(start + 1, N + 1):
            lo[i] = lo[i - 1] + (b_lo[k - 1][i - 1 - G_GRID] // (i - G_GRID))
            hi[i] = hi[i - 1] + cdiv(b_hi[k - 1][i - G_GRID], i - 1 - G_GRID)
            assert lo[i] <= hi[i]
        b_lo[k] = lo
        b_hi[k] = hi
    return b_lo, b_hi


def simplex_tail_ub(t_frac):
    """Exact pure-Fraction upper bound on sum_{k=7}^{floor(t)} c_k * b_k(t)
    using b_k(t) < t * (t - k)^{k-1} / (k! * (k-1)!)."""
    kmax = t_frac.numerator // t_frac.denominator
    tot = Fraction(0)
    for k in range(7, kmax + 1):
        if t_frac <= k:
            continue
        lam = 1 if (k % 2 == 0) else -1
        ck = k * (k - 1) // 2 - 3 * k + 4 - lam
        bk_ub = t_frac * ((t_frac - k) ** (k - 1)) / (math.factorial(k) * math.factorial(k - 1))
        tot += ck * bk_ub
    return tot


def eval_at_t(t_num, t_den, b_lo, b_hi, log2_lo, log2_hi, red_mode=None):
    """Evaluate exact rational intervals [lo, hi] for Phi_5 at t = t_num / t_den
    (requiring t * D2_GRID divisible by 6, so t, t/2, t/3 are exact grid points on D2_GRID and G_GRID)."""
    t_frac = Fraction(t_num, t_den)
    assert (t_num * D2_GRID) % (6 * t_den) == 0
    it2 = (t_num * D2_GRID) // t_den
    it = it2 * STEP2
    half_it = it // 2
    third_it = it // 3
    half_it2 = it2 // 2
    third_it2 = it2 // 3

    # Precompute B_lo[i], B_hi[i] = sum_{k=1}^{T_MAX_INT-1} b_k(i / G_GRID)
    # Note: for t <= 11, b_k(u) = 0 for k >= 11 when u <= 11 (exact!).
    # Double check: at t = 10.5, kmax = 10, so k = 1..10 is ALL nonzero b_k!
    assert t_frac < T_MAX_INT
    B_lo = [sum(b_lo[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]
    B_hi = [sum(b_hi[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]

    # 1. Total mass M(t) = B(t)
    M_lo = Fraction(B_lo[it], SCALE)
    M_hi = Fraction(B_hi[it], SCALE)

    # 2. 1D singletons n_A (u in [1, t/3]) and n_B (u in [t/3, t/2])
    nA_lo_i = 0
    nA_hi_i = 0
    for i in range(G_GRID + 1, third_it + 1):
        nA_lo_i += (it * B_lo[it - i]) // (i * (it - i))
        nA_hi_i += cdiv(it * B_hi[it - i + 1], (i - 1) * (it - i + 1))

    nB_lo_i = 0
    nB_hi_i = 0
    for i in range(third_it + 1, half_it + 1):
        nB_lo_i += (it * B_lo[it - i]) // (i * (it - i))
        nB_hi_i += cdiv(it * B_hi[it - i + 1], (i - 1) * (it - i + 1))

    nA_lo, nA_hi = Fraction(nA_lo_i, SCALE), Fraction(nA_hi_i, SCALE)
    nB_lo, nB_hi = Fraction(nB_lo_i, SCALE), Fraction(nB_hi_i, SCALE)

    # 3. 2D pairs p_AA (1/2 * int_{[1, t/3]^2, u+v <= t/2}) and p_AB (int_{[1, t/3] x [t/3, t/2], u+v <= t/2})
    # On interior box [i-1, i] x [j-1, j] (i + j <= half_it2):
    #   min at (i, j): it2 * B_lo[(it2 - i - j)*STEP2] // (i * j * (it2 - i - j))
    #   max at (i-1, j-1): cdiv(it2 * B_hi[(it2 - i - j + 2)*STEP2], (i - 1)*(j - 1)*(it2 - i - j + 2))
    # On diagonal boundary triangle (i + j == half_it2 + 1):
    #   lo contribution >= 0 (drop for lower bound; valid!)
    #   hi contribution <= cdiv(it2 * B_hi[(it2 - i - j + 2)*STEP2], 2 * (i - 1) * (j - 1) * (it2 - half_it2))
    def int2_box(i_start, i_end, j_start, j_end):
        lo_acc = 0
        hi_acc = 0
        for i in range(i_start, i_end + 1):
            j_lim_in = min(j_end, half_it2 - i)
            for j in range(j_start, j_lim_in + 1):
                lo_acc += (it2 * B_lo[(it2 - i - j) * STEP2]) // (i * j * (it2 - i - j))
                hi_acc += cdiv(it2 * B_hi[(it2 - i - j + 2) * STEP2], (i - 1) * (j - 1) * (it2 - i - j + 2))
            # Check diagonal triangle box j = half_it2 + 1 - i
            j_diag = half_it2 + 1 - i
            if j_start <= j_diag <= j_end:
                hi_acc += cdiv(
                    it2 * B_hi[(it2 - i - j_diag + 2) * STEP2],
                    2 * (i - 1) * (j_diag - 1) * (it2 - half_it2),
                )
        return Fraction(lo_acc, SCALE), Fraction(hi_acc, SCALE)

    pAA2_lo, pAA2_hi = int2_box(D2_GRID + 1, third_it2, D2_GRID + 1, third_it2)
    pAA_lo, pAA_hi = pAA2_lo / 2, pAA2_hi / 2
    pAB_lo, pAB_hi = int2_box(D2_GRID + 1, third_it2, third_it2 + 1, half_it2)

    # 4. Main expression: 4*M - 3*n_A - n_B + p_AA - p_AB
    #    (exact directed interval arithmetic)
    main_lo = 4 * M_lo - 3 * nA_hi - nB_hi + pAA_lo - pAB_hi
    main_hi = 4 * M_hi - 3 * nA_lo - nB_lo + pAA_hi - pAB_lo

    # 5. Penalty under 0 <= a <= M_cap (M_cap = 2):
    #    pen = M_cap * (2*log(2) + sum_{k=7}^{kmax} c_k * b_k(t))
    #    Using exact Buchstab ODE brackets b_lo[k][it] <= b_k(t) <= b_hi[k][it]
    #    (also record the 1-line elementary simplex upper bound for comparison!).
    tail_simplex_ub = simplex_tail_ub(t_frac)
    kmax = t_num // t_den
    tail_lo = Fraction(0)
    tail_hi = Fraction(0)
    for k in range(7, kmax + 1):
        lam = 1 if (k % 2 == 0) else -1
        ck = k * (k - 1) // 2 - 3 * k + 4 - lam
        tail_lo += ck * Fraction(b_lo[k][it], SCALE)
        tail_hi += ck * Fraction(b_hi[k][it], SCALE)
    assert tail_lo <= tail_hi <= tail_simplex_ub

    M_cap = Fraction(2)
    if red_mode == "wrong_cap_3":
        M_cap = Fraction(3)

    P_lo = (main_lo - M_cap * (2 * log2_hi + tail_hi)) / 5
    P_hi = (main_hi - M_cap * (2 * log2_lo + tail_lo)) / 5
    P_lo_simplex = (main_lo - M_cap * (2 * log2_hi + tail_simplex_ub)) / 5

    # Certified M_crit_lo: largest M_cap guaranteed to keep P(t) > 0
    M_crit_lo = main_lo / (2 * log2_hi + tail_hi)

    return {
        "t": f"{t_num}/{t_den}",
        "t_decimal": fmt_dec(t_frac, 2).lstrip("+"),
        "M_lo": rat(M_lo), "M_hi": rat(M_hi),
        "nA_lo": rat(nA_lo), "nA_hi": rat(nA_hi),
        "nB_lo": rat(nB_lo), "nB_hi": rat(nB_hi),
        "pAA_lo": rat(pAA_lo), "pAA_hi": rat(pAA_hi),
        "pAB_lo": rat(pAB_lo), "pAB_hi": rat(pAB_hi),
        "tail_lo": rat(tail_lo), "tail_hi": rat(tail_hi),
        "tail_simplex_ub": rat(tail_simplex_ub),
        "P_lo": rat(P_lo), "P_hi": rat(P_hi),
        "P_lo_simplex_approx": fmt_dec(P_lo_simplex, 6),
        "P_lo_approx": fmt_dec(P_lo, 6),
        "P_hi_approx": fmt_dec(P_hi, 6),
        "M_crit_lo_approx": fmt_dec(M_crit_lo, 4).lstrip("+"),
        "M_crit_lo": rat(M_crit_lo),
    }, P_lo, P_hi, M_crit_lo


def run_red(arm):
    if arm == "pointwise_k2_B":
        # Red control 1: Claiming Phi_5 <= 0 on balanced semiprimes (k=2, x_2 in (1/3, 1/2)) fails (+2 > 0)!
        val = 4 - 1 - 3 * 0 - 1
        assert val <= 0, f"RED PASS (expected fail): balanced semiprime has Phi_5 = +{val} > 0, requiring M cap on k=2 B!"
    elif arm == "wrong_cap_3":
        # Red control 2: At t = 10, M_cap = 3 fails to certify P(10) > 0!
        b_lo, b_hi = build_bk_brackets()
        l2_lo, l2_hi = log2_bracket()
        _, P_lo, _, _ = eval_at_t(10, 1, b_lo, b_hi, l2_lo, l2_hi, red_mode="wrong_cap_3")
        assert P_lo > 0, f"RED PASS (expected fail): at t=10 with M=3, P_lo = {fmt_dec(P_lo, 6)} <= 0!"
    elif arm == "t105_positive":
        # Red control 3: At t = 10.5 with M = 2, Phi_5 is strictly negative (cannot certify P(10.5) > 0)!
        b_lo, b_hi = build_bk_brackets()
        l2_lo, l2_hi = log2_bracket()
        _, P_lo, P_hi, _ = eval_at_t(21, 2, b_lo, b_hi, l2_lo, l2_hi)
        assert P_lo > 0, f"RED PASS (expected fail): at t=10.5 with M=2, P in [{fmt_dec(P_lo, 6)}, {fmt_dec(P_hi, 6)}] < 0!"
    else:
        raise SystemExit(f"Unknown --red arm: {arm}")


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--red":
        arm = sys.argv[2] if len(sys.argv) >= 3 else "pointwise_k2_B"
        run_red(arm)
        print("UNEXPECTED: red arm did not fail!")
        sys.exit(0)

    verify_pointwise_all_k()
    b_lo, b_hi = build_bk_brackets()
    l2_lo, l2_hi = log2_bracket()

    targets = [
        (9, 1, "positive"),
        (19, 2, "positive"),
        (10, 1, "positive"),
        (51, 5, "positive"),   # 10.2
        (52, 5, "positive"),   # 10.4
        (21, 2, "negative"),   # 10.5
    ]

    rows = []
    for (tn, td, expect_sign) in targets:
        row, P_lo, P_hi, Mc = eval_at_t(tn, td, b_lo, b_hi, l2_lo, l2_hi)
        if expect_sign == "positive":
            assert P_lo > 0, f"Expected P_lo > 0 at t={tn}/{td}, got {fmt_dec(P_lo, 6)}"
        else:
            assert P_hi < 0, f"Expected P_hi < 0 at t={tn}/{td}, got {fmt_dec(P_hi, 6)}"
        rows.append(row)
        print(f"t={row['t_decimal']:>5s}: P(M=2) in [{row['P_lo_approx']}, {row['P_hi_approx']}] | M_crit_lo={row['M_crit_lo_approx']} | PASS ({expect_sign})")

    out = {
        "schema": "r24_phi5_continuum_v1",
        "inequality": "Phi_5(L) = 4 - lambda(L) - 3*n_A(L) - n_B(L) + p_AA(L) - p_AB(L), A=(0,1/3], B=(1/3,1/2)",
        "G_GRID": G_GRID,
        "D2_GRID": D2_GRID,
        "SCALE": SCALE,
        "log2_lo": rat(l2_lo),
        "log2_hi": rat(l2_hi),
        "rows": rows,
    }

    if len(sys.argv) >= 2 and sys.argv[1] == "--write":
        out_path = Path(sys.argv[2])
        out_path.write_text(json.dumps(out, indent=2) + "\n")
        print(f"Wrote {out_path}")
    elif len(sys.argv) >= 2:
        ref = json.loads(Path(sys.argv[1]).read_text())
        assert ref["rows"] == out["rows"], "Mismatch against reference JSON!"
        print(f"EXACT MATCH against {sys.argv[1]}! ALL CHECKS PASS.")
    else:
        print("ALL CHECKS PASS (dry run).")


if __name__ == "__main__":
    main()
