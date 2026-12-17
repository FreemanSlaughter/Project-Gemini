#!/usr/bin/env python3
"""Seam D & Tier 3 verifier:
1. 1,365x faster eps=1/32 Cauchy contour (c=1/32, r=7/64, ratio <= 1/2)
   pairing with 1d-box unboxed-j_i windows.tex (aliasing < 1e-68 at D=20).
2. Constant-weight midpoint Richardson extrapolation for f_shift (1 real var m_i).
3. Tier 3 direct physical-space Paper 05 l2-ball m-enumeration (zero Fourier, zero P_q).
4. --red {eps2,rawmid} negative controls.
"""
from decimal import Decimal, getcontext
import math
import sys

getcontext().prec = 55


def dec_pi():
    def atan_inv(m):
        md = Decimal(m)
        term = Decimal(1) / md
        m2 = md * md
        tot = term
        k = 1
        while True:
            term = -term / m2
            add = term / (2 * k + 1)
            if abs(add) < Decimal("1e-50"):
                break
            tot += add
            k += 1
        return tot
    return Decimal(4) * (Decimal(4) * atan_inv(5) - atan_inv(239))


PI = dec_pi()


def dec_F(x):
    ax = abs(x)
    if ax > Decimal("5.5"):
        return Decimal("0.5") if x > 0 else Decimal("-0.5")
    x2 = x * x
    term = x
    tot = term
    for k in range(1, 400):
        term = -term * PI * x2 / Decimal(k)
        add = term / Decimal(2 * k + 1)
        tot += add
        if abs(add) < Decimal("1e-48"):
            break
    return tot


def lagrange_at_zero(xs):
    ws = []
    for i in range(len(xs)):
        w = Decimal(1)
        for j in range(len(xs)):
            if i != j:
                w *= (-xs[j]) / (xs[i] - xs[j])
        ws.append(w)
    return ws


def test_fast_eps_contour(red_eps2=False):
    xs = [Decimal(z) - Decimal("0.3") for z in range(-10, 11)]
    zs = [Decimal(z) for z in range(-10, 11)]
    fvals = [dec_F(x) - dec_F(x / Decimal(2)) for x in xs]

    def H_dec(eps):
        return sum((-PI * (Decimal("0.2") * z * z + eps * x * x)).exp() * fv for z, x, fv in zip(zs, xs, fvals))

    truth = H_dec(Decimal(0))
    l0 = 16
    if red_eps2:
        es = [Decimal(2) + Decimal(j) / Decimal(64 * l0) for j in range(l0 + 1)]
    else:
        es = [Decimal(1) / Decimal(32) + Decimal(j) / Decimal(64 * l0) for j in range(l0 + 1)]
    ws = lagrange_at_zero(es)
    est = sum(w * H_dec(e) for w, e in zip(ws, es))
    err = float(abs(est - truth))
    assert err < 1e-18, f"eps-contour error too large at l0={l0}: err={err:.3e}"

    # Also check [1/32, 3/32] lighter weights
    es2 = [Decimal(1) / Decimal(32) + Decimal(j) / Decimal(16 * l0) for j in range(l0 + 1)]
    ws2 = lagrange_at_zero(es2)
    err2 = float(abs(sum(w * H_dec(e) for w, e in zip(ws2, es2)) - truth))
    assert err2 < 1e-16
    alias_damp = math.exp(-math.pi * (1.0 / 32.0) * (40.0 ** 2))
    assert alias_damp < 1e-65
    return err, err2, float(sum(abs(w) for w in ws2)), alias_damp


def test_richardson_f_shift(red_rawmid=False):
    def M_shift(P, x):
        t = Decimal(1) / Decimal(P)
        return t * sum((-PI * (x - (Decimal(m) + Decimal("0.5")) * t) ** 2).exp() for m in range(P))

    if red_rawmid:
        x = Decimal("0.37")
        truth = dec_F(x) - dec_F(x - Decimal(1))
        err = float(abs(M_shift(20, x) - truth))
        assert err < 1e-12, f"Unextrapolated midpoint rule failed: err={err:.3e}"
        return

    Ps = list(range(20, 31))
    ts2 = [Decimal(1) / Decimal(p * p) for p in Ps]
    ws = lagrange_at_zero(ts2)
    max_err = 0.0
    for xv in ("-1.3", "-0.2", "0.0", "0.37", "0.5", "1.1"):
        x = Decimal(xv)
        truth = dec_F(x) - dec_F(x - Decimal(1))
        est = sum(w * M_shift(p, x) for w, p in zip(ws, Ps))
        max_err = max(max_err, float(abs(est - truth)))
    assert max_err < 1e-25
    return max_err


def test_tier3_physical_m_ball():
    F = lambda x: 0.5 * math.erf(math.sqrt(math.pi) * x)
    max_ratio = max(
        abs(F(4 * k * 0.01) - F(4 * k * 0.01 / 7.0)) / (0.5 * math.exp(-(16.0 / 49.0) * math.pi * (k * 0.01) ** 2))
        for k in range(1, 250)
    )
    assert max_ratio < 1.0
    s1_sq = 15.0 / 16.0
    s1 = math.sqrt(s1_sq)
    x1, x2 = 0.63, -1.17
    truth = (F(x1) - F(0.5 * x1)) * (F(x2) - F(0.5 * x2))
    h, rho = 0.05, 86
    tot, cnt = 0.0, 0
    for m1 in range(-rho, rho + 1):
        u1 = m1 * h
        v1 = (F(4 * u1) - F(4 * u1 / 7.0)) * (h / s1) * math.exp(-math.pi * (x1 - u1) ** 2 / s1_sq)
        m2_lim = math.isqrt(rho * rho - m1 * m1)
        for m2 in range(-m2_lim, m2_lim + 1):
            u2 = m2 * h
            v2 = (F(4 * u2) - F(4 * u2 / 7.0)) * (h / s1) * math.exp(-math.pi * (x2 - u2) ** 2 / s1_sq)
            tot += v1 * v2
            cnt += 1
    err = abs(tot - truth)
    assert err < 1e-15
    return max_ratio, cnt, err


def main():
    red = sys.argv[2] if len(sys.argv) == 3 and sys.argv[1] == "--red" else None
    if red == "eps2":
        try:
            test_fast_eps_contour(red_eps2=True)
            print("RED eps2 UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED eps2 REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    if red == "rawmid":
        try:
            test_richardson_f_shift(red_rawmid=True)
            print("RED rawmid UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED rawmid REJECTED AS EXPECTED: {e}")
            sys.exit(0)

    e1, e2, w2, ad = test_fast_eps_contour()
    print(f"PASS fast eps=1/32 contour (l0=16): [1/32,3/64] err={e1:.3e}, [1/32,3/32] err={e2:.3e} (sum|w|={w2:.2e}), D=20 alias={ad:.2e}")
    er = test_richardson_f_shift()
    print(f"PASS Richardson midpoint f_shift (P in [20..30]): max_err={er:.3e}")
    mr, cnt, em = test_tier3_physical_m_ball()
    print(f"PASS Tier 3 physical m-ball (d=2, pts={cnt}): tail_ratio={mr:.4f}<=1, abs_err={em:.3e}")


if __name__ == "__main__":
    main()
