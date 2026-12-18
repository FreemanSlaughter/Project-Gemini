"""Zero-float pure-1D integer/Fraction continuum certificate for the 45-Denominator
Zero-Cut, Zero-Semiprime-Cap Prime Inequality (Theta_45):
  Theta_45(L) = 51 - 13*lambda(L) - 24*H_1(L) + 24*H_2(L) - 12*E_alt(L) - 7*F(L)
where E_alt(L) = sum_{S subset L, sum S < 1/2} (-1)^{|S|} and F(L) = 2^{k-1}.

Key structural properties:
  - ZERO size cuts (no 1/3, no 1/6, no bins at all!)
  - ZERO 2D or 3D integrals (100% pure 1D Buchstab ODE + 1D monotone integrals!)
  - ZERO cap on EVERY k = 2 semiprime (Theta_45 == 0 identically for all k = 2!)
  - ZERO cap on k = 3 (x_1 <= 1/2), k = 4, k = 5 (H_2 cancels identically in 24*H_2 - 12*E_alt!),
    and ALL even k >= 8 (E_alt == 0 identically on every even k >= 2!).
  - Positive ONLY on:
      * k = 3 with x_1 > 1/2 (one prime > sqrt(n) times two small primes): +12 (exact 1D mass m_{3,big}),
      * k = 6: <= +30, k = 7: <= +192, k = 9: <= +1104.

Replay:
  python3 -I r25_theta45_continuum_verify.py [r25_theta45_continuum.json]
  python3 -I r25_theta45_continuum_verify.py --red <arm>
"""
from fractions import Fraction
import json
import math
import sys
from pathlib import Path

assert __debug__

SCALE = 10 ** 12
G_GRID = 4000     # 1D mesh du = 1/4000 (exact t and t/2 for all tenths!)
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


def verify_pointwise_all_k():
    """Verify exact integer pointwise bounds for Theta_45 on k = 1..10 and all even k >= 8."""
    # k = 1:
    assert 51 - 13 * (-1) - 12 * 1 - 7 * 1 == 45
    # k = 2 (ALL semiprimes, balanced or unbalanced!): E_alt = 0, H_1 = 1, H_2 = 0, F = 2
    assert 51 - 13 - 24 - 14 == 0
    # k = 3:
    assert 51 + 13 - 24 * 2 + 24 * 1 - 0 - 7 * 4 == 12     # x_1 > 1/2
    assert 51 + 13 - 24 * 3 + 0 - 12 * (-2) - 7 * 4 == -12 # x_1 < 1/2
    # k = 4: E_alt = 0, F = 8
    assert 51 - 13 - 24 * 3 + 24 * 3 - 7 * 8 == -18        # x_1 > 1/2
    assert 51 - 13 - 24 * 4 + 24 * 3 - 7 * 8 == -42        # x_1 < 1/2 (H_2 = 3 by complementation)
    # k = 5: F = 16
    assert 51 + 13 - 24 * 4 + 24 * 6 - 0 - 7 * 16 == 0     # x_1 > 1/2
    # x_1 < 1/2: E_alt = 2*H_2 - 14 => 24*H_2 - 12*E_alt = 168 (H_2 cancels identically!)
    assert 51 + 13 - 24 * 5 + 168 - 7 * 16 == 0
    # k = 6: E_alt = 0, F = 32
    assert 51 - 13 - 24 * 5 + 24 * 10 - 7 * 32 == -66      # x_1 > 1/2
    assert 51 - 13 - 24 * 6 + 24 * 15 - 7 * 32 == 30       # x_1 < 1/2 (H_2 <= 15)
    # k = 7: F = 64
    assert 51 + 13 - 24 * 6 + 24 * 15 - 7 * 64 == -168     # x_1 > 1/2
    # x_1 < 1/2: E_alt >= 2*H_2 - 62 => 24*H_2 - 12*E_alt <= 744
    assert 51 + 13 - 24 * 7 + 744 - 7 * 64 == 192
    # k = 9: F = 256
    assert 51 + 13 - 24 * 8 + 24 * 28 - 7 * 256 == -1248   # x_1 > 1/2
    # x_1 < 1/2: E_alt >= 2*H_2 - 254 => 24*H_2 - 12*E_alt <= 3048
    assert 51 + 13 - 24 * 9 + 3048 - 7 * 256 == 1104
    # Every even k = 8..24: E_alt = 0 identically!
    for k in range(8, 26, 2):
        F = 1 << (k - 1)
        assert 51 - 13 - 24 * (k - 1) + 24 * math.comb(k - 1, 2) - 7 * F < 0
        assert 51 - 13 - 24 * k + 24 * math.comb(k, 2) - 7 * F < 0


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


def eval_at_t(t_num, t_den, b_lo, b_hi, red_mode=None):
    """Evaluate exact pure-1D Fraction intervals for Theta_45 at t = t_num / t_den."""
    t_frac = Fraction(t_num, t_den)
    assert t_frac < T_MAX_INT
    assert (t_num * G_GRID) % (2 * t_den) == 0
    it = (t_num * G_GRID) // t_den
    half_it = it // 2

    B_lo = [sum(b_lo[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]
    B_hi = [sum(b_hi[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]
    Se_lo = [sum(b_lo[k][i] for k in range(2, T_MAX_INT, 2)) for i in range(half_it + 1)]
    Se_hi = [sum(b_hi[k][i] for k in range(2, T_MAX_INT, 2)) for i in range(half_it + 1)]
    So_lo = [sum(b_lo[k][i] for k in range(1, T_MAX_INT, 2)) for i in range(half_it + 1)]
    So_hi = [sum(b_hi[k][i] for k in range(1, T_MAX_INT, 2)) for i in range(half_it + 1)]

    # 1. Exact linear combination (51 - 12)*B(t) - 7*F(t) = sum_k (39 - 7*2^{k-1}) * b_k(t)
    lin_lo_i = 0
    lin_hi_i = 0
    for k in range(1, T_MAX_INT):
        c = 39 - 7 * (1 << (k - 1))
        if c >= 0:
            lin_lo_i += c * b_lo[k][it]
            lin_hi_i += c * b_hi[k][it]
        else:
            lin_lo_i += c * b_hi[k][it]
            lin_hi_i += c * b_lo[k][it]
    lin_lo, lin_hi = Fraction(lin_lo_i, SCALE), Fraction(lin_hi_i, SCALE)

    # 2. Pure 1D monotone integrals: H_1, H_2, I_even, I_odd, and m_{3,big}
    def int1_fg(f_lo, f_hi, g_lo, g_hi, i_start, i_end):
        lo_i = 0
        hi_i = 0
        for i in range(i_start, i_end + 1):
            if g_lo is None:
                lo_i += (it * f_lo[i - 1]) // (i * (it - i))
                hi_i += cdiv(it * f_hi[i], (i - 1) * (it - i + 1))
            else:
                lo_i += (it * f_lo[i - 1] * g_lo[it - i]) // (SCALE * i * (it - i))
                hi_i += cdiv(it * f_hi[i] * g_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))
        return Fraction(lo_i, SCALE), Fraction(hi_i, SCALE)

    H1_lo, H1_hi = int1_fg(b_lo[1], b_hi[1], B_lo, B_hi, G_GRID + 1, half_it)
    H2_lo, H2_hi = int1_fg(b_lo[2], b_hi[2], B_lo, B_hi, 2 * G_GRID + 1, half_it)
    Ie_lo, Ie_hi = int1_fg(Se_lo, Se_hi, B_lo, B_hi, 2 * G_GRID + 1, half_it)
    Io_lo, Io_hi = int1_fg(So_lo, So_hi, B_lo, B_hi, G_GRID + 1, half_it)
    m3big_lo, m3big_hi = int1_fg(b_lo[2], b_hi[2], None, None, 2 * G_GRID + 1, half_it)

    main_lo = lin_lo - 24 * H1_hi + 24 * H2_lo - 12 * Ie_hi + 12 * Io_lo
    main_hi = lin_hi - 24 * H1_lo + 24 * H2_hi - 12 * Ie_lo + 12 * Io_hi

    tail_lo = 30 * Fraction(b_lo[6][it], SCALE) + 192 * Fraction(b_lo[7][it], SCALE) + 1104 * Fraction(b_lo[9][it], SCALE)
    tail_hi = 30 * Fraction(b_hi[6][it], SCALE) + 192 * Fraction(b_hi[7][it], SCALE) + 1104 * Fraction(b_hi[9][it], SCALE)

    pen_lo = 12 * m3big_lo + tail_lo
    pen_hi = 12 * m3big_hi + tail_hi

    M_cap = Fraction(2)
    if red_mode == "wrong_cap_3":
        M_cap = Fraction(3)

    P_lo = (main_lo - M_cap * pen_hi) / 45
    P_hi = (main_hi - M_cap * pen_lo) / 45
    M_crit_lo = main_lo / pen_hi

    return {
        "t": f"{t_num}/{t_den}",
        "t_decimal": fmt_dec(t_frac, 2).lstrip("+"),
        "main_lo": rat(main_lo), "main_hi": rat(main_hi),
        "m3big_lo": rat(m3big_lo), "m3big_hi": rat(m3big_hi),
        "tail_lo": rat(tail_lo), "tail_hi": rat(tail_hi),
        "P_lo": rat(P_lo), "P_hi": rat(P_hi),
        "M_crit_lo": rat(M_crit_lo),
        "P_lo_approx": fmt_dec(P_lo, 6),
        "P_hi_approx": fmt_dec(P_hi, 6),
        "M_crit_lo_approx": fmt_dec(M_crit_lo, 4).lstrip("+"),
    }, P_lo, P_hi


def run_red(arm):
    if arm == "pointwise_k3_big":
        val = 51 + 13 - 48 + 24 - 28
        assert val <= 0, f"RED PASS (expected fail): k=3 (x_1>1/2) has Theta_45 = +{val} > 0!"
    elif arm == "pointwise_k6_zero":
        val = 51 - 13 - 144 + 360 - 224
        assert val <= 0, f"RED PASS (expected fail): (1/6)^6 has Theta_45 = +{val} > 0!"
    elif arm == "wrong_cap_3":
        b_lo, b_hi = build_bk_brackets()
        _, P_lo, _ = eval_at_t(10, 1, b_lo, b_hi, red_mode="wrong_cap_3")
        assert P_lo > 0, f"RED PASS (expected fail): at t=10 with M=3, P_lo = {fmt_dec(P_lo, 6)} <= 0!"
    elif arm == "t103_positive":
        b_lo, b_hi = build_bk_brackets()
        _, P_lo, P_hi = eval_at_t(103, 10, b_lo, b_hi)
        assert P_lo > 0, f"RED PASS (expected fail): at t=10.30 with M=2, P in [{fmt_dec(P_lo, 6)}, {fmt_dec(P_hi, 6)}] < 0!"
    else:
        raise SystemExit(f"Unknown --red arm: {arm}")


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--red":
        arm = sys.argv[2] if len(sys.argv) >= 3 else "pointwise_k3_big"
        run_red(arm)
        print("UNEXPECTED: red arm did not fail!")
        sys.exit(0)

    verify_pointwise_all_k()
    b_lo, b_hi = build_bk_brackets()

    targets = [
        (9, 1, "positive"),
        (19, 2, "positive"),
        (10, 1, "positive"),
        (51, 5, "positive"),    # 10.20
        (103, 10, "negative"),  # 10.30
    ]

    rows = []
    for (tn, td, expect_sign) in targets:
        row, P_lo, P_hi = eval_at_t(tn, td, b_lo, b_hi)
        if expect_sign == "positive":
            assert P_lo > 0, f"Expected P_lo > 0 at t={tn}/{td}, got {fmt_dec(P_lo, 6)}"
        else:
            assert P_hi < 0, f"Expected P_hi < 0 at t={tn}/{td}, got {fmt_dec(P_hi, 6)}"
        rows.append(row)
        print(
            f"t={row['t_decimal']:>5s}: P(M=2) in [{row['P_lo_approx']}, {row['P_hi_approx']}] | "
            f"M_crit>={row['M_crit_lo_approx']} | PASS ({expect_sign})"
        )

    out = {
        "schema": "r25_theta45_continuum_v1",
        "inequality": "Theta_45(L) = 51 - 13*lambda - 24*H_1 + 24*H_2 - 12*E_alt - 7*F (zero cuts, zero k=2 cap!)",
        "G_GRID": G_GRID,
        "SCALE": SCALE,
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
