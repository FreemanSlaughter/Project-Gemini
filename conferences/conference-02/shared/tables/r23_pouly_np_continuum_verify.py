"""Zero-float pure-Fraction generator and verifier for the Continuum Pouly R(1) <-> Paper 04 V
Neyman-Pearson Reduction Theorem and the exact continuum kernel bound sup R_1(a) < -3/100.

Replay:
  python3 -I r23_pouly_np_continuum_verify.py [r23_pouly_np_continuum.json]
"""
from fractions import Fraction
import json
import math
import sys
from pathlib import Path

assert __debug__


def rat(x):
    return {"num": str(x.numerator), "den": str(x.denominator)}


def round_outward(lo, hi, scale=10 ** 12):
    assert lo <= hi
    a = (lo * scale).numerator // (lo * scale).denominator
    b_num = (hi * scale).numerator
    b_den = (hi * scale).denominator
    b = (b_num + b_den - 1) // b_den
    lo_r = Fraction(a, scale)
    hi_r = Fraction(b, scale)
    assert lo_r <= lo and hi <= hi_r
    return lo_r, hi_r


def atan_bracket(x, n_pairs=12):
    """Exact alternating Taylor bracket [lo, hi] for atan(x), 0 < x < 1."""
    s = Fraction(0)
    x2 = x * x
    p = x
    for k in range(2 * n_pairs):
        term = p / (2 * k + 1)
        if k % 2 == 0:
            s += term
        else:
            s -= term
        p *= x2
    lo = s
    hi = s + p / (4 * n_pairs + 1)
    assert lo < hi
    return lo, hi


def pi_bracket():
    """Machin formula: pi = 16 atan(1/5) - 4 atan(1/239)."""
    a5_lo, a5_hi = atan_bracket(Fraction(1, 5), 14)
    a239_lo, a239_hi = atan_bracket(Fraction(1, 239), 6)
    lo = 16 * a5_lo - 4 * a239_hi
    hi = 16 * a5_hi - 4 * a239_lo
    assert hi - lo < Fraction(1, 10 ** 16)
    return round_outward(lo, hi, 10 ** 14)


def sqrt2_bracket():
    """Exact rational bracket for sqrt(2) via squared inequality."""
    lo = Fraction(14142135623730, 10 ** 13)
    hi = Fraction(14142135623731, 10 ** 13)
    assert lo * lo < 2 < hi * hi
    return lo, hi


def log2_bracket():
    """Exact bracket for log(2) = 2 * sum_{k>=0} (1/3)^{2k+1} / (2k+1)."""
    x = Fraction(1, 3)
    s = Fraction(0)
    p = x
    for k in range(20):
        s += 2 * p / (2 * k + 1)
        p *= x * x
    # Tail <= 2 * p / 41 * (1 / (1 - 1/9)) = 2 * p / 41 * 9/8
    tail = 2 * p * Fraction(9, 8 * 41)
    lo = s
    hi = s + tail
    assert hi - lo < Fraction(1, 10 ** 16)
    return round_outward(lo, hi, 10 ** 14)


def exp_bracket(y, n_terms=24):
    """Exact bracket [lo, hi] for exp(y) with 0 <= y <= 1."""
    assert Fraction(0) <= y <= Fraction(1)
    s = Fraction(0)
    term = Fraction(1)
    for k in range(n_terms):
        s += term
        term = term * y / (k + 1)
    # Remainder <= term * (1 / (1 - y/(n_terms+1))) <= term * 2
    lo = s
    hi = s + 2 * term
    assert lo <= hi
    return round_outward(lo, hi, 10 ** 14)


def sin_bracket_point(x, n_pairs=8):
    """Exact alternating Taylor bracket for sin(x), 0 <= x <= 2."""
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


def sin_lo_at(x_lo):
    """Since sin is strictly increasing on [0, pi/2], sin(x) >= sin(x_lo) >= sin_bracket_point(x_lo)[0]."""
    assert Fraction(0) <= x_lo <= Fraction(3, 2)
    return sin_bracket_point(x_lo)[0]


def K_integral_lower(u_hi, pi_lo, panels=256):
    """Exact pure-Fraction LOWER bound on 2 * int_{u_hi}^{1/2} K(x) dx.

    Since x -> sin(pi*x/4)/x is strictly decreasing on (0, 1/2] and
    x -> sin(pi*(1-x)/4)/(1-x) is strictly increasing on (0, 1/2],
    on every panel [a, b] subset (0, 1/2] we have for all x in [a, b]:
      K(x) = 4 * (sin(pi*x/4)/x) * (sin(pi*(1-x)/4)/(1-x))
           >= 4 * (sin(pi_lo * b / 4) / b) * (sin(pi_lo * (1 - a) / 4) / (1 - a)).
    """
    half = Fraction(1, 2)
    assert Fraction(0) < u_hi < half
    dx = (half - u_hi) / panels
    total = Fraction(0)
    for i in range(panels):
        a = u_hi + i * dx
        b = a + dx
        s1 = sin_lo_at(pi_lo * b / 4) / b
        s2 = sin_lo_at(pi_lo * (1 - a) / 4) / (1 - a)
        total += 4 * s1 * s2 * dx
    return 2 * total


def bessel_const_upper(pi_hi, s2_hi):
    """Exact pure-Fraction UPPER bound on I_2 + sum_{m>=2} I_{2m} = pi*sqrt(2)/4 + 2 * sum_{r>=1} I_{4r}.

    Since 0 < 2*sin(pi*x/4)/x <= pi/2 on (0, 1] and vol(Delta_{k}) = 1/(k-1)!,
    I_{4r} <= (pi/2)^{4r} / ((4r)! * (4r - 1)!).
    Sum geometric tail for r >= 3 with ratio <= (pi/2)^4 / (12*11*10*9 * 11*10*9*8) < 1/10^6.
    """
    p2 = pi_hi / 2
    t1 = (p2 ** 4) / (math.factorial(4) * math.factorial(3))
    t2 = (p2 ** 8) / (math.factorial(8) * math.factorial(7))
    t3 = (p2 ** 12) / (math.factorial(12) * math.factorial(11))
    # Ratio for r >= 3 is bounded by p2^4 / (13*14*15*16 * 12*13*14*15) < 1/1000, so tail <= 2 * t3
    tail_hi = 2 * (t1 + t2 + 2 * t3)
    base_hi = pi_hi * s2_hi / 4
    total_hi = base_hi + tail_hi
    return round_outward(total_hi, total_hi, 10 ** 12)[1], round_outward(tail_hi, tail_hi, 10 ** 12)[1]


def u_star_upper(V0, log2_lo):
    """Since u_*(V0) = 1 - 2^{V0/2 - 1} = 1 - (1/2) * exp((V0/2) * log 2),
    an UPPER bound on u_*(V0) comes from a LOWER bound on exp((V0/2) * log 2)."""
    arg_lo = (V0 / 2) * log2_lo
    assert Fraction(0) <= arg_lo <= Fraction(1)
    exp_lo, _ = exp_bracket(arg_lo)
    u_hi = Fraction(1) - Fraction(1, 2) * exp_lo
    return round_outward(u_hi, u_hi, 10 ** 12)[1]


def build_and_verify(red_mode=None):
    pi_lo, pi_hi = pi_bracket()
    s2_lo, s2_hi = sqrt2_bracket()
    l2_lo, l2_hi = log2_bracket()

    C_hi, bessel_2tail_hi = bessel_const_upper(pi_hi, s2_hi)

    rows = []
    specs = [
        ("kernel_continuum_p04", Fraction(1223097939, 10 ** 9), Fraction(-7, 200), Fraction(-9, 250)),
        ("critical_v1196", Fraction(1196, 1000), Fraction(-1, 500), Fraction(-3, 1000)),
        ("red_below_crit_v1190", Fraction(1190, 1000), None, Fraction(0)),
    ]

    for name, V0, green_ub, red_ub in specs:
        u_hi = u_star_upper(V0, l2_lo)
        int_lo = K_integral_lower(u_hi, pi_lo, panels=256)
        int_lo_r = round_outward(int_lo, int_lo, 10 ** 12)[0]
        R1_hi = C_hi - int_lo_r

        if red_mode == name:
            # Planted false claim: assert R1_hi < red_ub (must fail!)
            assert R1_hi < red_ub, f"RED CONTROL TRIGGERED ({name}): R1_hi={float(R1_hi):+.8f} >= {float(red_ub):+.8f}"
            raise RuntimeError("Red control unexpectedly passed!")

        if green_ub is not None:
            assert R1_hi < green_ub, f"Green failed on {name}: {float(R1_hi)} >= {float(green_ub)}"
            assert not (R1_hi < red_ub), f"Red threshold unexpectedly satisfied on {name}"
        else:
            # For red_below_crit_v1190, verify the bound is POSITIVE (fails to certify R1 < 0)
            assert R1_hi > Fraction(0), f"Expected positive UB for {name}, got {float(R1_hi)}"

        rows.append({
            "name": name,
            "V0": rat(V0),
            "V0_dec": f"{float(V0):.9f}",
            "u_star_hi": rat(u_hi),
            "u_star_hi_dec": f"{float(u_hi):.9f}",
            "two_int_K_lo": rat(int_lo_r),
            "two_int_K_lo_dec": f"{float(int_lo_r):.9f}",
            "R1_upper_bound": rat(R1_hi),
            "R1_upper_bound_dec": f"{float(R1_hi):+.9f}",
            "certified_lt": rat(green_ub) if green_ub is not None else None,
            "red_threshold_fails": rat(red_ub),
        })

    doc = {
        "schema": "r23_pouly_np_continuum_v1",
        "description": (
            "Zero-float pure-Fraction certificate for the Continuum Pouly R(1) <-> Paper 04 V "
            "Neyman-Pearson Reduction Theorem (0 <= a <= 2, full continuum, zero discretization): "
            "R_1(a) <= pi*sqrt(2)/4 + 2*sum_{r>=1} (pi/2)^{4r}/((4r)!(4r-1)!) - 2*int_{u_*(V_0)}^{1/2} K(x) dx. "
            "Certifies sup R_1(a) < -7/200 (-0.03546) in the continuum Paper 04 Selberg-type kernel subclass "
            "(V_0 = 1.223097939), and R_1(a) < -1/500 (-0.00248) for any continuum law with V(a) >= 1.196, "
            "while V_0 = 1.190 fails to force R_1 < 0."
        ),
        "panels": 256,
        "pi_bracket": [rat(pi_lo), rat(pi_hi)],
        "sqrt2_bracket": [rat(s2_lo), rat(s2_hi)],
        "log2_bracket": [rat(l2_lo), rat(l2_hi)],
        "bessel_2tail_hi": rat(bessel_2tail_hi),
        "C_upper_bound": rat(C_hi),
        "C_upper_bound_dec": f"{float(C_hi):.9f}",
        "rows": rows,
    }
    return doc


if __name__ == "__main__":
    red_mode = None
    json_path = None
    write_path = None
    args = sys.argv[1:]
    if "--red" in args:
        idx = args.index("--red")
        red_mode = args[idx + 1]
    elif "--write" in args:
        idx = args.index("--write")
        write_path = args[idx + 1]
    else:
        for a in args:
            if not a.startswith("-"):
                json_path = a
    doc = build_and_verify(red_mode=red_mode)
    s = json.dumps(doc, indent=2) + "\n"
    if write_path is not None:
        Path(write_path).write_text(s)
        print(f"Wrote {write_path}")
    elif json_path is not None:
        assert s == Path(json_path).read_text(), "JSON mismatch!"
        print("EXACT JSON MATCH & ZERO-FLOAT VERIFICATION PASS")
    for r in doc["rows"]:
        print(f"  {r['name']:22s}: V0={r['V0_dec']}, u*<={r['u_star_hi_dec']}, 2*intK>={r['two_int_K_lo_dec']}, R1<={r['R1_upper_bound_dec']}")
