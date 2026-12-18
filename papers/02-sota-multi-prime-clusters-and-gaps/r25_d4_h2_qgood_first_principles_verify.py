#!/usr/bin/env python3
"""Standalone ZERO-ORACLE, ZERO-FLOAT, STDLIB-ONLY first-principles verifier for
D4_PB3_H2 (k = 2,517, H_2 <= 22,070) M_max, P_bad (2D Chernoff), Mk_ub (artanh),
and algebraic Q_good excision chain!

Imports ONLY json, os, sys, fractions.Fraction -- zero mpmath, zero Arb, zero math, zero floats!
Replays from scratch directly from raw coeffs_int and exact rational grids:
  1. Exact rational interval Horner M_max over 256 boxes + B_3 simplex envelope.
  2. Exact rational cell probabilities p_cell (checking sum == 1 identically on every bin!),
     elementary halving+Taylor upper bracket exp_hi (zero log!), exact integer 2517-th power
     pow_hi, and union bound over all 64 v-bins covering [delta/rho, T].
  3. Exact artanh rational upper bound on log(2517) and Mk_ub = (1+eps)*k/(k-1)*log(k).
  4. Pure algebraic squared inequality (Q_lo + Q_good - loss)^2 >= 4 * Q_lo * Q_good
     (zero sqrt!) and rho * Q_good > 2.
  5. Three independent --red controls (`--red1`, `--red2`, `--red3`) that MUST exit 1.
"""
import json
import os
import sys
from fractions import Fraction


def ceil_sig(x: Fraction, bits: int = 96) -> Fraction:
    if x == 0:
        return Fraction(0)
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    shift = bits - e
    if shift >= 0:
        q = -((-(x.numerator << shift)) // x.denominator)
        return Fraction(q, 1 << shift)
    den = x.denominator << (-shift)
    q = -((-x.numerator) // den)
    return Fraction(q << (-shift), 1)


def floor_sig(x: Fraction, bits: int = 96) -> Fraction:
    if x == 0:
        return Fraction(0)
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    shift = bits - e
    if shift >= 0:
        q = (x.numerator << shift) // x.denominator
        return Fraction(q, 1 << shift)
    den = x.denominator << (-shift)
    q = x.numerator // den
    return Fraction(q << (-shift), 1)


def exp_lo_pos(x: Fraction, bits: int = 96) -> Fraction:
    assert x >= 0
    s = 0
    y = x
    while y > Fraction(1, 2):
        y /= 2
        s += 1
    acc = Fraction(1)
    term = Fraction(1)
    for j in range(1, 21):
        term = term * y / j
        acc += term
    u = floor_sig(acc, bits)
    for _ in range(s):
        u = floor_sig(u * u, bits)
    return u


def exp_hi(x: Fraction, bits: int = 96) -> Fraction:
    if x < 0:
        return ceil_sig(Fraction(1) / exp_lo_pos(-x, bits), bits)
    s = 0
    y = x
    while y > Fraction(1, 2):
        y /= 2
        s += 1
    acc = Fraction(1)
    term = Fraction(1)
    for j in range(1, 21):
        term = term * y / j
        acc += term
    rem = 2 * (term * y / 21)
    u = ceil_sig(acc + rem, bits)
    for _ in range(s):
        u = ceil_sig(u * u, bits)
    return u


def pow_hi(base: Fraction, exp_int: int, bits: int = 96) -> Fraction:
    assert base >= 0 and exp_int >= 0
    res = Fraction(1)
    b = ceil_sig(base, bits)
    e = exp_int
    while e > 0:
        if e & 1:
            res = ceil_sig(res * b, bits)
        e >>= 1
        if e > 0:
            b = ceil_sig(b * b, bits)
    return res


def artanh_hi(z: Fraction, n_terms: int) -> Fraction:
    assert 0 <= z < 1
    z2 = z * z
    zp = z
    acc = Fraction(0)
    for j in range(n_terms):
        acc += zp / (2 * j + 1)
        zp *= z2
    return acc + zp / ((2 * n_terms + 1) * (1 - z2))


def iv_horner(coeffs, y_lo: Fraction, y_hi: Fraction):
    lo = coeffs[-1]
    hi = coeffs[-1]
    for c in reversed(coeffs[:-1]):
        p1, p2, p3, p4 = lo * y_lo, lo * y_hi, hi * y_lo, hi * y_hi
        lo = min(p1, p2, p3, p4) + c
        hi = max(p1, p2, p3, p4) + c
    return lo, hi


def verify(data: dict) -> None:
    k = int(data["k"])
    m = int(data["m"])
    assert k == 2517 and m == 2
    T = Fraction(*data["T"])
    c = Fraction(*data["c"])
    eps = Fraction(*data["eps"])
    s_min = Fraction(*data["s_min"])
    omega = Fraction(*data["omega"])
    delta = Fraction(*data["delta"])
    rho = Fraction(*data["rho"])

    # Polymath8a Thm 2.4(i) exact checks
    assert rho == Fraction(1, 4) + omega
    assert 600 * omega + 180 * delta < 7
    assert 320 * omega + 90 * delta < 4
    assert 68 * omega + 14 * delta < 1
    assert 280 * omega + 20 * delta < 4
    assert 2 * rho * (1 + eps) < 1

    sigma = Fraction(1) + eps
    W_I = sigma - s_min
    a = Fraction(k - 1) / c
    kappa = (Fraction(1, 4) + delta / 2) / rho
    u0 = delta / rho
    assert u0 < T

    # 1. Exact pure-Fraction M_max check
    sb = int(data["scale_bits"])
    denom_c = 1 << sb
    P = [[Fraction(ci, denom_c) for ci in comp] for comp in data["coeffs_int"]]
    N_m = int(data["N_m_boxes"])
    dy = W_I / N_m
    z_cap = sigma / T
    M_max = Fraction(0)
    for bi in range(N_m):
        y_lo, y_hi = bi * dy, (bi + 1) * dy
        v0_lo, v0_hi = iv_horner(P[0], y_lo, y_hi)
        v2_lo, v2_hi = iv_horner(P[1], y_lo, y_hi)
        v3_lo, v3_hi = iv_horner(P[2], y_lo, y_hi)
        v23_lo, v23_hi = v2_lo + v3_lo, v2_hi + v3_hi
        z_lo = min(Fraction(0), v2_lo * z_cap, v23_lo * z_cap)
        z_hi = max(Fraction(0), v2_hi * z_cap, v23_hi * z_cap)
        M_max = max(M_max, abs(v0_lo + z_lo), abs(v0_hi + z_hi))
    M_max_hi = Fraction(*data["M_max_hi"])
    assert M_max <= M_max_hi, f"M_max failed: {M_max} > {M_max_hi}"

    # 2. Exact pure-Fraction 2D Chernoff P_bad check (contiguous v-bins covering [u0, T])
    inv_m2 = (1 + a * T) / T
    v_bins = data["v_bins"]
    assert len(v_bins) >= 1
    assert Fraction(*v_bins[0]["v_lo"]) == u0, "v-grid does not start at delta/rho"
    assert Fraction(*v_bins[-1]["v_hi"]) == T, "v-grid does not end at T"
    P_bad_tot = Fraction(0)
    prev_v = u0
    for idx, b in enumerate(v_bins):
        vm = Fraction(*b["v_lo"])
        vp = Fraction(*b["v_hi"])
        assert vm == prev_v and vm < vp, f"v-grid gap at bin {idx}"
        prev_v = vp
        al = Fraction(*b["alpha"])
        be = Fraction(*b["beta"])
        assert al >= 0 and be >= 0
        thresh = kappa - 2 * vp
        assert thresh > 0
        diff = al - be

        pts1 = [Fraction(*q) for q in b["pts1"]]
        pts2 = [Fraction(*q) for q in b["pts2"]]
        assert pts1[0] == 0 and pts1[-1] == vm
        assert pts2[0] == vm and pts2[-1] == T
        for j in range(len(pts1) - 1):
            assert pts1[j] < pts1[j + 1]
        for j in range(len(pts2) - 1):
            assert pts2[j] < pts2[j + 1]

        prob_sum = Fraction(0)
        mgf_hi = Fraction(0)
        for ta, tb in zip(pts1[:-1], pts1[1:]):
            pc = inv_m2 * (tb - ta) / ((1 + a * ta) * (1 + a * tb))
            prob_sum += pc
            mgf_hi += pc * exp_hi(-be * ta)
        for ta, tb in zip(pts2[:-1], pts2[1:]):
            pc = inv_m2 * (tb - ta) / ((1 + a * ta) * (1 + a * tb))
            prob_sum += pc
            mgf_hi += pc * exp_hi(diff * (tb if diff >= 0 else ta))
        assert prob_sum == Fraction(1), f"bin {idx}: cell probabilities do not sum to 1"

        mgf_k_hi = pow_hi(ceil_sig(mgf_hi, 96), k, 96)
        pref_hi = exp_hi(be * sigma - al * thresh, 96)
        p_bin_hi = ceil_sig(pref_hi * mgf_k_hi, 96)
        claimed_bin = Fraction(int(b["p_bin_hi_num"]), int(b["p_bin_hi_den"]))
        assert p_bin_hi <= claimed_bin, f"bin {idx}: p_bin_hi exceeds claimed"
        P_bad_tot += p_bin_hi

    P_bad_hi = Fraction(*data["P_bad_hi"])
    assert P_bad_tot <= P_bad_hi, f"P_bad_tot exceeds P_bad_hi: {P_bad_tot} > {P_bad_hi}"

    # 3. Exact artanh log(2517) and Mk_ub
    assert 2517 == (1 << 11) * Fraction(2517, 2048)
    ln_k_calc = 11 * (2 * artanh_hi(Fraction(1, 3), 24)) + 2 * artanh_hi(Fraction(2517 - 2048, 2517 + 2048), 16)
    ln_k_hi = Fraction(*data["log_k_hi"])
    assert ln_k_calc <= ln_k_hi, "log(2517) upper bound failed"
    Mk_ub_hi = Fraction(*data["Mk_ub_hi"])
    assert sigma * Fraction(k, k - 1) * ln_k_hi <= Mk_ub_hi, "Mk_ub upper bound failed"

    # 4. Pure algebraic Q_good check (ZERO sqrt!)
    Q_lo = Fraction(*data["Q_lo_input"])
    I_lo = Fraction(*data["I_lo_input"])
    loss_hi = Fraction(*data["loss_term_hi"])
    assert Mk_ub_hi * M_max_hi * M_max_hi * P_bad_hi / I_lo <= loss_hi, "loss_term upper bound failed"

    Q_good = Fraction(*data["Q_good_qq"])
    assert 0 < Q_good < Q_lo
    lhs = Q_lo + Q_good - loss_hi
    assert lhs > 0 and lhs * lhs >= 4 * Q_lo * Q_good, "Algebraic sqrt(Q_lo)-sqrt(loss) >= sqrt(Q_good) failed"

    margin = rho * Q_good - Fraction(m)
    assert margin == Fraction(*data["rho_Q_good_minus_2"])
    assert margin > 0, f"rho * Q_good <= {m}"
    print(f"[GREEN] Zero-oracle pure-QQ D4_PB3_H2 (k={k}) verified: M_max<={M_max_hi}, P_bad<={P_bad_hi}, Q_good>={Q_good}, rho*Q_good - 2 = {margin} > 0")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r25_d4_h2_qgood_first_principles.json")
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            jpath = a
            break
    data = json.load(open(jpath))

    if "--red1" in sys.argv:
        # Red 1: tighten M_max_hi below true exact rational Horner bound -> must fail!
        data["M_max_hi"] = [7, 1]
        try:
            verify(data)
        except AssertionError as e:
            print(f"[RED1 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red2" in sys.argv:
        # Red 2: delete one v-bin (break coverage of [delta/rho, T]) -> must fail!
        data["v_bins"].pop(10)
        try:
            verify(data)
        except AssertionError as e:
            print(f"[RED2 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red3" in sys.argv:
        # Red 3: inflate Q_good_qq by +1/1000 above algebraic sqrt bound -> must fail!
        q = Fraction(*data["Q_good_qq"]) + Fraction(1, 1000)
        data["Q_good_qq"] = [q.numerator, q.denominator]
        try:
            verify(data)
        except AssertionError as e:
            print(f"[RED3 EXPECTED FAIL] {e}")
            return 1
        return 0

    verify(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
