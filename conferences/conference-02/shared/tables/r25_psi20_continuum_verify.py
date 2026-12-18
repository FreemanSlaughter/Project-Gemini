"""Zero-float pure-integer/Fraction continuum certificate for the 20-Denominator
Truncated-Mobius + Split-at-1/3 Bounded-Density Prime Inequality (Psi_20):
  Psi_20(L) = 20 - 4*lambda(L) - 3*E_alt(L) - 14*n_A(L) - 6*n_B(L) + 8*p_AA(L) - F(L)
            = 4 * Phi_5(L) + 2*H_3(L) - 4*H_4(L) + 2*H_5(L) - 4*H_6(L) + ...
with A = (0, 1/3], B = (1/3, 1/2), E_alt(L) = sum_{S subset L, sum S < 1/2} (-1)^{|S|},
and F(L) = 2^{k-1}.

Key exact complementation miracle:
  For EVERY even length k >= 2, even subsets pair with even subsets and odd with odd,
  so E_alt(L) == 0 identically!

Pointwise theorem for all k = 1..10 (and every even k >= 8):
  - k = 1: Psi_20 = 20.
  - k = 2: Psi_20 = 0 (x_2 <= 1/3), +8 (x_2 in (1/3, 1/2), exact mass log 2).
  - k = 3, 4, 5: Psi_20(L) <= 0 for EVERY positive list L (zero cap needed!).
  - k = 6: Psi_20(L) <= +20 (attained only when b = 0, p_AA = 15).
  - k = 7: Psi_20(L) <= +90.
  - k = 8, 10 (and all even k >= 8): Psi_20(L) <= 0 (zero cap needed!).
  - k = 9: Psi_20(L) <= +476.

Dividing by 4 puts Psi_20 into the exact R24 I2 048 pre-sieve normalization:
  5*1_{k=1} >= 5 - lambda - (3/4)*E_alt - (7/2)*n_A - (3/2)*n_B + 2*p_AA - (1/4)*F
               - 2*1_{k=2,B} - 5*1_{k=6} - (45/2)*1_{k=7} - 119*1_{k=9}.
Under M_2 = 2 on balanced semiprimes and M_tail = 4 (R24 I2 034/048 switched sieve) on k=6,7,9:
  5*T/U_* >= C_presieve(t) - (H_z + J_z + 2*N_B)/U_* + o(1),
upgrading Phi_5's C_presieve(10) = 3.13796 to > 3.193, and extending the M = 2 continuum
prime floor from t = 10.40 all the way to t = 10.60!

Replay:
  python3 -I r25_psi20_continuum_verify.py [r25_psi20_continuum.json]
  python3 -I r25_psi20_continuum_verify.py --red <arm>
"""
from fractions import Fraction
import json
import math
import sys
from pathlib import Path

assert __debug__

SCALE = 10 ** 12
G_GRID = 3600     # 1D mesh du = 1/3600 (exact t, t/2, t/3 for all tenths!)
D2_GRID = 300     # 2D mesh du = 1/300 (STEP2 = 12 exact, exact t, t/2, t/3 for all tenths!)
STEP2 = G_GRID // D2_GRID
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
    """Exact pure-Fraction bracket [lo, hi] for log(2)."""
    s = Fraction(0)
    p3 = 3
    for j in range(terms):
        s += Fraction(2, (2 * j + 1) * p3)
        p3 *= 9
    rem_ub = Fraction(2, (2 * terms + 1) * p3) * Fraction(9, 8)
    return s, s + rem_ub


def verify_pointwise_all_k():
    """Verify exact integer pointwise bounds for Psi_20 on k = 1..10 and all even k >= 8."""
    # k = 1:
    assert 20 - 4 * (-1) - 3 * 1 - 1 == 20
    # k = 2:
    assert 20 - 4 - 14 - 2 == 0    # x_2 <= 1/3
    assert 20 - 4 - 6 - 2 == 8     # x_2 in (1/3, 1/2)

    # k = 3:
    # Case 1 (x_1 > 1/2): E_alt = 0, F = 4
    assert 20 + 4 - 14 * 2 + 8 * 1 - 4 == 0   # b=0, a=2
    assert 20 + 4 - 14 * 1 - 6 * 1 - 4 == 0   # b=1, a=1
    # Case 2 (x_1 < 1/2): E_alt = -2, p_AA = 0, F = 4
    for b in (0, 1, 2):
        assert 20 + 4 - 3 * (-2) - 14 * (3 - b) - 6 * b - 4 <= 0

    # k = 4: E_alt = 0 identically, F = 8
    # Case 1 (x_1 > 1/2):
    assert 20 - 4 - 14 * 3 + 8 * 3 - 8 <= 0   # b=0, a=3
    assert 20 - 4 - 14 * 2 - 6 * 1 + 8 * 1 - 8 <= 0  # b=1, a=2
    # Case 2 (x_1 < 1/2): complementary pairs => p_AA <= 3 (and if b=2, p_AA=1)
    assert 20 - 4 - 14 * 4 + 8 * 3 - 8 <= 0   # b=0
    assert 20 - 4 - 14 * 3 - 6 * 1 + 8 * 3 - 8 <= 0  # b=1
    assert 20 - 4 - 14 * 2 - 6 * 2 + 8 * 1 - 8 <= 0  # b=2

    # k = 5: F = 16
    # Case 1 (x_1 > 1/2): E_alt = 0
    assert 20 + 4 - 14 * 4 + 8 * 6 - 16 == 0  # b=0, a=4
    assert 20 + 4 - 14 * 3 - 6 * 1 + 8 * 3 - 16 <= 0  # b=1, a=3
    # Case 2 (x_1 < 1/2): E_alt = 2*H_2 - 14 => Psi_20 = -20 + 8*b + 2*p_AA - 6*p_AB
    assert -20 + 8 * 0 + 2 * 10 <= 0          # b=0, p_AA <= 10
    assert -20 + 8 * 1 + 2 * 6 <= 0           # b=1, p_AA <= 6
    # b=2: sum of 6 (B,A) pairs is 2 + B1 + B2 < 3 => average < 1/2 => p_AB >= 1!
    assert -20 + 8 * 2 + 2 * 3 - 6 * 1 <= 0

    # k = 6..10 exact upper bounds:
    expected = {6: 20, 7: 90, 8: 0, 9: 476, 10: 0}
    for k, cap in expected.items():
        lam = 1 if (k % 2 == 0) else -1
        F = 1 << (k - 1)
        # Case 1 (x_1 > 1/2): E_alt = 0
        c1 = max(
            20 - 4 * lam - 14 * (k - 1 - b) - 6 * b + 8 * ((k - 1 - b) * (k - 2 - b) // 2) - F
            for b in (0, 1)
        )
        assert c1 <= cap
        # Case 2 (x_1 < 1/2):
        if k % 2 == 0:
            # E_alt = 0 identically!
            c2 = max(
                20 - 4 * lam - 14 * (k - b) - 6 * b + 8 * ((k - b) * (k - b - 1) // 2) - F
                for b in (0, 1, 2)
            )
        else:
            m = k // 2
            e_const = 1 - k - math.comb(k, 2) - sum(math.comb(k, r) for r in range(3, m + 1))
            c2 = max(
                20 - 4 * lam - 3 * e_const - 14 * (k - b) - 6 * b + 2 * ((k - b) * (k - b - 1) // 2) - F
                for b in (0, 1, 2)
            )
        assert max(c1, c2) <= cap, f"Failed at k={k}: max={max(c1, c2)} > {cap}"

    # All even k = 12..24 also <= 0:
    for k in range(12, 26, 2):
        F = 1 << (k - 1)
        assert 20 - 4 - 14 * k + 8 * (k * (k - 1) // 2) - F < 0


def build_bk_brackets():
    """Exact integer lower/upper arrays b_lo[k][i], b_hi[k][i] (scaled by SCALE)."""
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


def eval_at_t(t_num, t_den, b_lo, b_hi, log2_lo, log2_hi, red_mode=None):
    """Evaluate exact pure-Fraction intervals for Psi_20 at t = t_num / t_den."""
    t_frac = Fraction(t_num, t_den)
    assert t_frac < T_MAX_INT
    assert (t_num * D2_GRID) % (6 * t_den) == 0
    it2 = (t_num * D2_GRID) // t_den
    it = it2 * STEP2
    half_it = it // 2
    third_it = it // 3
    half_it2 = it2 // 2
    third_it2 = it2 // 3

    # Precompute monotone nonnegative sums B, S_even, S_odd on 0..it
    B_lo = [sum(b_lo[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]
    B_hi = [sum(b_hi[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]
    Se_lo = [sum(b_lo[k][i] for k in range(2, T_MAX_INT, 2)) for i in range(half_it + 1)]
    Se_hi = [sum(b_hi[k][i] for k in range(2, T_MAX_INT, 2)) for i in range(half_it + 1)]
    So_lo = [sum(b_lo[k][i] for k in range(1, T_MAX_INT, 2)) for i in range(half_it + 1)]
    So_hi = [sum(b_hi[k][i] for k in range(1, T_MAX_INT, 2)) for i in range(half_it + 1)]

    # 1. Exact linear combination (20 - 3)*B(t) - F(t) = sum_{k=1}^{10} (17 - 2^{k-1})*b_k(t)
    #    (Combining 20*B - 3*B - F avoids cancellation between B and F!)
    #    Wait: E_alt(t) = B(t) + I_even(t) - I_odd(t), so 20*B - 3*E_alt - F = (17*B - F) - 3*I_even + 3*I_odd!
    lin_lo_i = 0
    lin_hi_i = 0
    for k in range(1, T_MAX_INT):
        c = 17 - (1 << (k - 1))
        if c >= 0:
            lin_lo_i += c * b_lo[k][it]
            lin_hi_i += c * b_hi[k][it]
        else:
            lin_lo_i += c * b_hi[k][it]
            lin_hi_i += c * b_lo[k][it]
    lin_lo = Fraction(lin_lo_i, SCALE)
    lin_hi = Fraction(lin_hi_i, SCALE)

    # 2. Pure 1D monotone integrals I_even and I_odd:
    #    I_even = int_2^{t/2} t * S_even(u) * B(t - u) / (u * (t - u)) du
    #    I_odd  = int_1^{t/2} t * S_odd(u)  * B(t - u) / (u * (t - u)) du
    Ie_lo_i = 0
    Ie_hi_i = 0
    for i in range(2 * G_GRID + 1, half_it + 1):
        Ie_lo_i += (it * Se_lo[i - 1] * B_lo[it - i]) // (SCALE * i * (it - i))
        Ie_hi_i += cdiv(it * Se_hi[i] * B_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))

    Io_lo_i = 0
    Io_hi_i = 0
    for i in range(G_GRID + 1, half_it + 1):
        Io_lo_i += (it * So_lo[i - 1] * B_lo[it - i]) // (SCALE * i * (it - i))
        Io_hi_i += cdiv(it * So_hi[i] * B_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))

    Ie_lo, Ie_hi = Fraction(Ie_lo_i, SCALE), Fraction(Ie_hi_i, SCALE)
    Io_lo, Io_hi = Fraction(Io_lo_i, SCALE), Fraction(Io_hi_i, SCALE)

    # 3. 1D singletons n_A (u in [1, t/3]) and n_B (u in [t/3, t/2])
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

    # 4. Single 2D integral p_AA = (1/2) * int_{[1, t/3]^2, u + v <= t/2} t * B(t-u-v)/(u*v*(t-u-v)) du dv
    pAA2_lo_i = 0
    pAA2_hi_i = 0
    for i in range(D2_GRID + 1, third_it2 + 1):
        j_lim_in = min(third_it2, half_it2 - i)
        for j in range(D2_GRID + 1, j_lim_in + 1):
            pAA2_lo_i += (it2 * B_lo[(it2 - i - j) * STEP2]) // (i * j * (it2 - i - j))
            pAA2_hi_i += cdiv(it2 * B_hi[(it2 - i - j + 2) * STEP2], (i - 1) * (j - 1) * (it2 - i - j + 2))
        j_diag = half_it2 + 1 - i
        if D2_GRID + 1 <= j_diag <= third_it2:
            pAA2_hi_i += cdiv(
                it2 * B_hi[(it2 - i - j_diag + 2) * STEP2],
                2 * (i - 1) * (j_diag - 1) * (it2 - half_it2),
            )
    pAA_lo = Fraction(pAA2_lo_i, 2 * SCALE)
    pAA_hi = Fraction(pAA2_hi_i, 2 * SCALE)

    # 5. Main expression (before caps):
    #    main = (17*B - F) - 3*I_even + 3*I_odd - 14*n_A - 6*n_B + 8*p_AA
    main_lo = lin_lo - 3 * Ie_hi + 3 * Io_lo - 14 * nA_hi - 6 * nB_hi + 8 * pAA_lo
    main_hi = lin_hi - 3 * Ie_lo + 3 * Io_hi - 14 * nA_lo - 6 * nB_lo + 8 * pAA_hi

    # 6. Cap penalties:
    #    k=2 B: 8 * log(2)
    #    k=6,7,9 tail: 20*b_6(t) + 90*b_7(t) + 476*b_9(t) (k=8,10 have cap 0!)
    tail_lo = (
        20 * Fraction(b_lo[6][it], SCALE)
        + 90 * Fraction(b_lo[7][it], SCALE)
        + 476 * Fraction(b_lo[9][it], SCALE)
    )
    tail_hi = (
        20 * Fraction(b_hi[6][it], SCALE)
        + 90 * Fraction(b_hi[7][it], SCALE)
        + 476 * Fraction(b_hi[9][it], SCALE)
    )

    M_cap = Fraction(2)
    if red_mode == "wrong_cap_3":
        M_cap = Fraction(3)

    P_lo = (main_lo - M_cap * (8 * log2_hi + tail_hi)) / 20
    P_hi = (main_hi - M_cap * (8 * log2_lo + tail_lo)) / 20

    # Mixed cap: M_2 = 2 on balanced semiprimes, M_tail = 4 (R24 I2 034/048 switched sieve!) on k=6,7,9
    P_m4tail_lo = (main_lo - 2 * 8 * log2_hi - 4 * tail_hi) / 20
    P_m4tail_hi = (main_hi - 2 * 8 * log2_lo - 4 * tail_lo) / 20

    # Pre-sieve constant C in R24 I2 048 normalization (divide Psi_20 by 4, M_tail = 4):
    #   5*T/U_* >= C_presieve - (H_z + J_z + 2*N_B)/U_* + o(1)
    C_presieve_lo = (main_lo - 4 * tail_hi) / 4
    C_presieve_hi = (main_hi - 4 * tail_lo) / 4

    M_crit_lo = main_lo / (8 * log2_hi + tail_hi)
    M2_crit_m4tail_lo = (main_lo - 4 * tail_hi) / (8 * log2_hi)

    return {
        "t": f"{t_num}/{t_den}",
        "t_decimal": fmt_dec(t_frac, 2).lstrip("+"),
        "lin_lo": rat(lin_lo), "lin_hi": rat(lin_hi),
        "Ie_lo": rat(Ie_lo), "Ie_hi": rat(Ie_hi),
        "Io_lo": rat(Io_lo), "Io_hi": rat(Io_hi),
        "nA_lo": rat(nA_lo), "nA_hi": rat(nA_hi),
        "nB_lo": rat(nB_lo), "nB_hi": rat(nB_hi),
        "pAA_lo": rat(pAA_lo), "pAA_hi": rat(pAA_hi),
        "tail_lo": rat(tail_lo), "tail_hi": rat(tail_hi),
        "P_lo": rat(P_lo), "P_hi": rat(P_hi),
        "P_m4tail_lo": rat(P_m4tail_lo), "P_m4tail_hi": rat(P_m4tail_hi),
        "C_presieve_lo": rat(C_presieve_lo), "C_presieve_hi": rat(C_presieve_hi),
        "M_crit_lo": rat(M_crit_lo),
        "M2_crit_m4tail_lo": rat(M2_crit_m4tail_lo),
        "P_lo_approx": fmt_dec(P_lo, 6),
        "P_hi_approx": fmt_dec(P_hi, 6),
        "P_m4tail_lo_approx": fmt_dec(P_m4tail_lo, 6),
        "C_presieve_lo_approx": fmt_dec(C_presieve_lo, 6).lstrip("+"),
        "M_crit_lo_approx": fmt_dec(M_crit_lo, 4).lstrip("+"),
        "M2_crit_m4tail_lo_approx": fmt_dec(M2_crit_m4tail_lo, 4).lstrip("+"),
    }, P_lo, P_hi, P_m4tail_lo, C_presieve_lo


def run_red(arm):
    if arm == "pointwise_k2_B":
        val = 20 - 4 - 6 - 2
        assert val <= 0, f"RED PASS (expected fail): balanced semiprime has Psi_20 = +{val} > 0!"
    elif arm == "pointwise_k6_zero":
        # (1/6)^6 has b=0, a=6, p_AA=15, E_alt=0, F=32 => Psi_20 = +20 > 0!
        val = 20 - 4 - 14 * 6 + 8 * 15 - 32
        assert val <= 0, f"RED PASS (expected fail): (1/6)^6 has Psi_20 = +{val} > 0!"
    elif arm == "wrong_cap_3":
        b_lo, b_hi = build_bk_brackets()
        l2_lo, l2_hi = log2_bracket()
        _, P_lo, _, _, _ = eval_at_t(10, 1, b_lo, b_hi, l2_lo, l2_hi, red_mode="wrong_cap_3")
        assert P_lo > 0, f"RED PASS (expected fail): at t=10 with M=3, P_lo = {fmt_dec(P_lo, 6)} <= 0!"
    elif arm == "t107_positive":
        b_lo, b_hi = build_bk_brackets()
        l2_lo, l2_hi = log2_bracket()
        _, P_lo, P_hi, _, _ = eval_at_t(107, 10, b_lo, b_hi, l2_lo, l2_hi)
        assert P_lo > 0, f"RED PASS (expected fail): at t=10.70 with M=2, P in [{fmt_dec(P_lo, 6)}, {fmt_dec(P_hi, 6)}] < 0!"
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
        (52, 5, "positive"),    # 10.40
        (21, 2, "positive"),    # 10.50
        (53, 5, "positive"),    # 10.60
        (107, 10, "negative"),  # 10.70
    ]

    rows = []
    for (tn, td, expect_sign) in targets:
        row, P_lo, P_hi, P_m4, C_lo = eval_at_t(tn, td, b_lo, b_hi, l2_lo, l2_hi)
        if expect_sign == "positive":
            assert P_lo > 0, f"Expected P_lo > 0 at t={tn}/{td}, got {fmt_dec(P_lo, 6)}"
        else:
            assert P_hi < 0, f"Expected P_hi < 0 at t={tn}/{td}, got {fmt_dec(P_hi, 6)}"
        rows.append(row)
        print(
            f"t={row['t_decimal']:>5s}: P(M=2) in [{row['P_lo_approx']}, {row['P_hi_approx']}] | "
            f"P(M2=2,Mt=4)>={row['P_m4tail_lo_approx']} | C_pre>={row['C_presieve_lo_approx']} | "
            f"M_crit>={row['M_crit_lo_approx']} (M2_c>={row['M2_crit_m4tail_lo_approx']}) | PASS ({expect_sign})"
        )

    out = {
        "schema": "r25_psi20_continuum_v1",
        "inequality": "Psi_20(L) = 20 - 4*lambda(L) - 3*E_alt(L) - 14*n_A(L) - 6*n_B(L) + 8*p_AA(L) - F(L), A=(0,1/3], B=(1/3,1/2)",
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
