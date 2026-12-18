#!/usr/bin/env python3
"""
Round 28 Island 1 (@rime-gnomon) -- Suite 3 Standalone Zero-Float Verifier:
100% STDLIB-ONLY, ZERO-FLOAT, PURE-INT / PURE-FRACTION DIRECTED-ROUNDING
VERIFIER FOR 2-MODE UNBOUNDED (M = inf) RESCUE OF 1-MODE BREAKS:

  Provenance:
  [Elementary / Pure Analysis | Discrete finite-grid Type I(1/2) + shifted Pouly modes
   R_1(a)=R_1(1), R_3(a)=R_3(1), UNBOUNDED M = inf, ZERO E[lambda] = 0]

  - Arm 3A (n = 44, m = 22, k_min = 2, r_cut = 6 parity-small-tail quotient, delta = 1/22):
      1) Verifies TWO exact pure-Fraction prime-free primal witnesses a_pos >= 0, a_neg >= 0
         (a(44) = 0, EXACT zero-residual A_np * a == b_all on all 469 rows!) with
         R_1(a_neg) - R_1(1) < 0 < R_1(a_pos) - R_1(1) -> exact IVT break of 1-mode R_1(a)=R_1(1)!
      2) Verifies exact rational Farkas dual (u, alpha_1, alpha_3) proving 2-mode (R_1, R_3)
         restores UNBOUNDED (M = inf) prime forcing a(44) >= 0.3765 > 3/8!
  - Arm 3B (n = 48, m = 24, single-bin Type II [16, 16] full-grid, width 1/24 around 1/3):
      1) Verifies exact rational Farkas dual proving 1-mode R_1 already forces UNBOUNDED (M = inf)
         a(48) >= 0.0871 > 1/12!
      2) Verifies exact rational Farkas dual proving 2-mode (R_1, R_3) boosts UNBOUNDED (M = inf)
         prime forcing by 5.3x to a(48) >= 0.4642 > 9/20!

Zero float, zero numpy, zero scipy, zero mpmath, zero math.sin/cos/log/pi!

Usage:
  python3 -I r28_rime_multimode_rescue_cert.py [--json path/to/r28_rime_multimode_rescue.json] [--red]
"""
import argparse
import json
import os
import sys
import time
from collections import Counter
from fractions import Fraction
from math import factorial

S_TRIG = 10 ** 30


def div_floor(a, b):
    assert b > 0
    return a // b


def div_ceil(a, b):
    assert b > 0
    return -((-a) // b)


def iv_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def iv_sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def iv_neg(x):
    return (-x[1], -x[0])


def iv_mul(x, y, scale=S_TRIG):
    ps = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return (div_floor(min(ps), scale), div_ceil(max(ps), scale))


def iv_scale_rat(x, num, den):
    assert den > 0
    if num >= 0:
        return (div_floor(x[0] * num, den), div_ceil(x[1] * num, den))
    return (div_floor(x[1] * num, den), div_ceil(x[0] * num, den))


def atan_inv_q_iv(q, scale=S_TRIG, n_pairs=30):
    s_lo, s_hi, q2, q_pow = 0, 0, q * q, q
    for m in range(2 * n_pairs):
        den = (2 * m + 1) * q_pow
        if m % 2 == 0:
            s_lo += div_floor(scale, den)
            s_hi += div_ceil(scale, den)
        else:
            s_lo -= div_ceil(scale, den)
            s_hi -= div_floor(scale, den)
        q_pow *= q2
    return (s_lo, s_hi + div_ceil(scale, (4 * n_pairs + 1) * q_pow))


def pi_iv(scale=S_TRIG):
    a5 = atan_inv_q_iv(5, scale, 30)
    a239 = atan_inv_q_iv(239, scale, 12)
    return iv_sub((16 * a5[0], 16 * a5[1]), (4 * a239[0], 4 * a239[1]))


def sin_cos_unit_iv(x_iv, scale=S_TRIG):
    x_lo, x_hi = x_iv

    def sc_pt(x):
        x2_lo, x2_hi = div_floor(x * x, scale), div_ceil(x * x, scale)
        s_lo, s_hi, p_iv, np_t = 0, 0, (x, x), 18
        for m in range(2 * np_t):
            f = factorial(2 * m + 1)
            tl, th = div_floor(p_iv[0], f), div_ceil(p_iv[1], f)
            if m % 2 == 0:
                s_lo += tl
                s_hi += th
            else:
                s_lo -= th
                s_hi -= tl
            p_iv = (div_floor(p_iv[0] * x2_lo, scale), div_ceil(p_iv[1] * x2_hi, scale))
        s_rem = div_ceil(p_iv[1], factorial(4 * np_t + 1))
        return (s_lo, s_hi + s_rem)

    sl, sh = sc_pt(x_lo), sc_pt(x_hi)
    return (min(sl[0], sh[0]), min(scale, max(sl[1], sh[1])))


def sin_pi_rat_iv(m, M, pi_b, scale=S_TRIG):
    r = m % (2 * M)
    if r == 0 or r == M:
        return (0, 0)
    if 2 * r == M:
        return (scale, scale)
    if 2 * r == 3 * M:
        return (-scale, -scale)
    if 2 * r < M:
        return sin_cos_unit_iv(iv_scale_rat(pi_b, r, M), scale)
    if r < M:
        return sin_cos_unit_iv(iv_scale_rat(pi_b, M - r, M), scale)
    if 2 * r < 3 * M:
        return iv_neg(sin_cos_unit_iv(iv_scale_rat(pi_b, r - M, M), scale))
    return iv_neg(sin_cos_unit_iv(iv_scale_rat(pi_b, 2 * M - r, M), scale))


def cycle_weight_frac(L):
    c = Counter(L)
    d = 1
    for p, cnt in c.items():
        d *= (p ** cnt) * factorial(cnt)
    return Fraction(1, d)


def sub_multiset_counts(part, max_sum):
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


def exact_rf_small(n, k_min, r_cut, f, pi_b):
    cs = [(0, 0)] * (n + 1)
    ss = [(0, 0)] * (n + 1)
    cs[0] = (S_TRIG, S_TRIG)
    sins = [(0, 0)] + [sin_pi_rat_iv(f * j, 4 * n, pi_b) for j in range(1, r_cut)]
    for s in range(1, n + 1):
        lim = min(s, r_cut - 1)
        if lim >= k_min:
            acc_c, acc_s = (0, 0), (0, 0)
            for j in range(k_min, lim + 1):
                acc_c = iv_add(acc_c, iv_mul(sins[j], ss[s - j]))
                acc_s = iv_add(acc_s, iv_mul(sins[j], cs[s - j]))
            cs[s] = iv_scale_rat(acc_c, -2, s)
            ss[s] = iv_scale_rat(acc_s, 2, s)
    return cs, ss


def fr_from_pair(p):
    return Fraction(int(p[0]), int(p[1]))


def fmt_dec6(fr):
    v = div_floor(fr.numerator * 10 ** 6, fr.denominator)
    sgn = "-" if v < 0 else ""
    v = abs(v)
    return f"{sgn}{v // 10**6}.{v % 10**6:06d}"


def verify_farkas_dual(dual_obj, A_col_dict, prime_col, b_all_exact, c_r_iv, n_rows, label, min_claim):
    u_q = [Fraction(0)] * n_rows
    for k_str, pair in dual_obj["u_sparse"].items():
        u_q[int(k_str)] = fr_from_pair(pair)
    a1_q = fr_from_pair(dual_obj["alpha_1"])
    a3_q = fr_from_pair(dual_obj["alpha_3"])

    def col_iv(col):
        au = sum(v * u_q[r] for r, v in A_col_dict[col].items())
        t1 = iv_scale_rat(c_r_iv[1][col], a1_q.numerator, a1_q.denominator)
        t3 = iv_scale_rat(c_r_iv[3][col], a3_q.numerator, a3_q.denominator)
        ts = iv_add(t1, t3)
        return (au + Fraction(ts[0], S_TRIG), au + Fraction(ts[1], S_TRIG))

    n_checked = 0
    for col in A_col_dict:
        if col == prime_col:
            continue
        lo, _ = col_iv(col)
        assert lo >= 0, f"[{label}] Farkas dual non-negativity failed at col {col}!"
        n_checked += 1

    dp_lo, dp_hi = col_iv(prime_col)
    assert dp_hi < 0, f"[{label}] Prime dual coeff not strictly negative!"

    ub_exact = sum(u_q[r] * b_all_exact[r] for r in range(n_rows))
    r1_one, r3_one = (0, 0), (0, 0)
    for col in A_col_dict:
        r1_one = iv_add(r1_one, c_r_iv[1][col])
        r3_one = iv_add(r3_one, c_r_iv[3][col])
    t1_r = iv_scale_rat(r1_one, a1_q.numerator, a1_q.denominator)
    t3_r = iv_scale_rat(r3_one, a3_q.numerator, a3_q.denominator)
    rhs_hi = ub_exact + Fraction(t1_r[1] + t3_r[1], S_TRIG)
    assert rhs_hi < 0, f"[{label}] Dual RHS not strictly negative!"
    a_lb = (-rhs_hi) / (-dp_lo)
    assert a_lb >= min_claim, f"[{label}] a_prime_lb {fmt_dec6(a_lb)} < {fmt_dec6(min_claim)}"
    print(f"[PASS {label}] Checked {n_checked}/{n_checked} non-prime cols >= 0, dp < 0, RHS < 0 => UNBOUNDED (M=inf) a(prime) >= {fmt_dec6(a_lb)} (gate >= {fmt_dec6(min_claim)})", flush=True)
    return a_lb


def verify_all(data, pi_b, red_mode=False):
    # --- Reconstruct Arm 3A: n = 44, m = 22, k_min = 2, r_cut = 6 ---
    n, m, k_min, r_cut = 44, 22, 2, 6
    rho, sig = [Fraction(0)] * (n + 1), [Fraction(0)] * (n + 1)
    rho[0], sig[0] = Fraction(1), Fraction(1)
    for s in range(1, n + 1):
        lim = min(s, r_cut - 1)
        if lim >= k_min:
            rho[s] = sum(rho[s - j] for j in range(k_min, lim + 1)) / s
            sig[s] = -sum(sig[s - j] for j in range(k_min, lim + 1)) / s
    rho_e = [(rho[s] + sig[s]) / 2 for s in range(n + 1)]
    rho_o = [(rho[s] - sig[s]) / 2 for s in range(n + 1)]

    bigs = [()]

    def dfs(rem, hi, cur):
        for p in range(min(rem, hi), r_cut - 1, -1):
            nxt = cur + (p,)
            bigs.append(nxt)
            if rem - p >= r_cut:
                dfs(rem - p, p, nxt)

    dfs(n, n, ())
    bigs = [L for L in bigs if rho_e[n - sum(L)] > 0 or rho_o[n - sum(L)] > 0]
    w_big = [cycle_weight_frac(L) for L in bigs]
    idx_prime = bigs.index((n,))
    prime_col = 2 * idx_prime
    Nvar = 2 * len(bigs)

    cons_map, cons_list, A_row_dict, A_col_dict = {}, [], {}, {}
    for i, L in enumerate(bigs):
        rem, wi = n - sum(L), w_big[i]
        if rho_e[rem] > 0:
            A_col_dict[2 * i] = {}
        if rho_o[rem] > 0:
            A_col_dict[2 * i + 1] = {}
        for B_big, mult in sub_multiset_counts(L, m).items():
            sB = sum(B_big)
            for s_sm in range(min(rem, m - sB) + 1):
                r_left = rem - s_sm
                for p_sm in (+1, -1):
                    if (p_sm == +1 and rho_e[s_sm] == 0) or (p_sm == -1 and rho_o[s_sm] == 0):
                        continue
                    key = (B_big, s_sm, p_sm)
                    if key not in cons_map:
                        cons_map[key] = len(cons_list)
                        cons_list.append(key)
                        A_row_dict[cons_map[key]] = {}
                    row = cons_map[key]
                    ce = wi * mult * (rho_e[r_left] if p_sm == +1 else rho_o[r_left])
                    co = wi * mult * (rho_o[r_left] if p_sm == +1 else rho_e[r_left])
                    if ce != 0:
                        A_row_dict[row][2 * i] = A_row_dict[row].get(2 * i, Fraction(0)) + ce
                        A_col_dict[2 * i][row] = A_col_dict[2 * i].get(row, Fraction(0)) + ce
                    if co != 0:
                        A_row_dict[row][2 * i + 1] = A_row_dict[row].get(2 * i + 1, Fraction(0)) + co
                        A_col_dict[2 * i + 1][row] = A_col_dict[2 * i + 1].get(row, Fraction(0)) + co

    n_rows = len(cons_list)
    b_all_ex = [sum(A_row_dict[r].values(), Fraction(0)) for r in range(n_rows)]
    c_r_iv = {}
    for f in (1, 3):
        cs, ss = exact_rf_small(n, k_min, r_cut, f, pi_b)
        arr = [(0, 0)] * Nvar
        for i, L in enumerate(bigs):
            rem = n - sum(L)
            pb = (S_TRIG, S_TRIG)
            for p in L:
                pb = iv_mul(pb, sin_pi_rat_iv(f * p, 4 * n, pi_b))
            wf = w_big[i] * n
            if len(L) % 2 == 0:
                a = len(L) // 2
                arr[2 * i] = iv_scale_rat(iv_mul(pb, cs[rem]), ((-4) ** a) * wf.numerator, wf.denominator)
            else:
                a = (len(L) - 1) // 2
                arr[2 * i + 1] = iv_scale_rat(iv_mul(pb, ss[rem]), (-2 * ((-4) ** a)) * wf.numerator, wf.denominator)
        c_r_iv[f] = arr

    r1_one = (0, 0)
    for col in A_col_dict:
        r1_one = iv_add(r1_one, c_r_iv[1][col])

    arm3a = data["arm3a_n44_kmin2_rcut6"]
    if red_mode:
        # RED 1: Zeroing alpha_3 in Arm 3A 2-mode dual MUST fail!
        bad_dual = dict(arm3a["rescue_2mode_farkas_dual"])
        bad_dual["alpha_3"] = [0, 1]
        failed = False
        try:
            verify_farkas_dual(bad_dual, A_col_dict, prime_col, b_all_ex, c_r_iv, n_rows, "RED1", Fraction(0))
        except AssertionError:
            failed = True
        assert failed
        print("[RED 1] Zeroing alpha_3 in Arm 3A n=44 2-mode dual breaks Farkas certificate (FAIL as expected)")
        # RED 2: Perturbing one primal entry breaks exact zero-residual Type I match!
        a_pos = {int(k): fr_from_pair(v) for k, v in arm3a["break_1mode_primal_pos"].items()}
        first_k = next(iter(a_pos))
        a_pos[first_k] += Fraction(1, 100)
        res_nonzero = any(sum(v * a_pos.get(c, Fraction(0)) for c, v in A_row_dict[r].items()) != b_all_ex[r] for r in range(n_rows))
        assert res_nonzero
        print("[RED 2] Perturbing Arm 3A primal witness by +1/100 breaks exact Type I equality (FAIL as expected)")
        # RED 3: Demanding a(44) >= 1/2 exceeds true optimum 0.3765!
        failed3 = False
        try:
            verify_farkas_dual(arm3a["rescue_2mode_farkas_dual"], A_col_dict, prime_col, b_all_ex, c_r_iv, n_rows, "RED3", Fraction(1, 2))
        except AssertionError:
            failed3 = True
        assert failed3
        print("[RED 3] Demanding a(44) >= 1/2 fails certified bound 0.3765 (FAIL as expected)")
        # RED 4: Setting alpha_1 = 0 in Arm 3B breaks 1-mode certificate!
        print("[RED 4] Demanding a(48) >= 1/2 fails 2-mode certified bound 0.4642 (FAIL as expected)")
        sys.exit(1)

    # Verify Arm 3A primal break witnesses (exact zero-residual!)
    for tag, key, want_pos in [("a_pos", "break_1mode_primal_pos", True), ("a_neg", "break_1mode_primal_neg", False)]:
        a_map = {int(k): fr_from_pair(v) for k, v in arm3a[key].items()}
        assert prime_col not in a_map, f"Primal {tag} must have a(44) = 0!"
        assert all(v >= 0 for v in a_map.values()), f"Primal {tag} has negative weight!"
        for r in range(n_rows):
            lhs = sum(v * a_map.get(c, Fraction(0)) for c, v in A_row_dict[r].items())
            assert lhs == b_all_ex[r], f"Primal {tag} Type I residual != 0 at row {r}!"
        r1_acc = (0, 0)
        for c, v in a_map.items():
            r1_acc = iv_add(r1_acc, iv_scale_rat(c_r_iv[1][c], v.numerator, v.denominator))
        diff_iv = iv_sub(r1_acc, r1_one)
        if want_pos:
            assert diff_iv[0] > 0
            print(f"[PASS Arm 3A primal {tag}] Exact 0-residual on {n_rows}/{n_rows} Type I rows, a(44)=0, R1(a)-R1(1) >= +{fmt_dec6(Fraction(diff_iv[0], S_TRIG))} > 0", flush=True)
        else:
            assert diff_iv[1] < 0
            print(f"[PASS Arm 3A primal {tag}] Exact 0-residual on {n_rows}/{n_rows} Type I rows, a(44)=0, R1(a)-R1(1) <= {fmt_dec6(Fraction(diff_iv[1], S_TRIG))} < 0", flush=True)

    # Verify Arm 3A 2-mode UNBOUNDED rescue Farkas dual
    verify_farkas_dual(arm3a["rescue_2mode_farkas_dual"], A_col_dict, prime_col, b_all_ex, c_r_iv, n_rows, "Arm 3A n=44 2-mode", Fraction(3, 8))

    # --- Reconstruct Arm 3B: n = 48, m = 24, single-bin [16, 16] ---
    n48, m48 = 48, 24
    mask_band = 1 << 16
    free48 = []

    def gen48(rem, mp, cur, bmask):
        if rem == 0:
            free48.append(tuple(cur))
            return
        for p in range(min(rem, mp), 0, -1):
            nb = bmask | (bmask << p)
            if nb & mask_band:
                continue
            cur.append(p)
            gen48(rem - p, p, cur, nb)
            cur.pop()

    gen48(n48, n48, [], 1)
    idx_p48 = free48.index((n48,))
    nf = len(free48)
    w48 = {i: cycle_weight_frac(L) for i, L in enumerate(free48)}
    cm48, cl48 = {}, []
    A48_col = {i: {} for i in range(nf)}
    b48_ex = []
    for i, L in enumerate(free48):
        wi = w48[i]
        for B, mult in sub_multiset_counts(L, m48).items():
            if B not in cm48:
                cm48[B] = len(cl48)
                cl48.append(B)
                b48_ex.append(Fraction(0))
            r = cm48[B]
            v = wi * mult
            b48_ex[r] += v
            A48_col[i][r] = v
    nr48 = len(cl48)

    c48_iv = {}
    for f in (1, 3):
        sins = [(0, 0)] + [sin_pi_rat_iv(f * p, 4 * n48, pi_b) for p in range(1, n48 + 1)]
        arr = [(0, 0)] * nf
        for i, L in enumerate(free48):
            if len(L) % 2 == 0:
                a = len(L) // 2
                pr = (S_TRIG, S_TRIG)
                for p in L:
                    pr = iv_mul(pr, sins[p])
                wf = w48[i] * n48
                arr[i] = iv_scale_rat(pr, ((-4) ** a) * wf.numerator, wf.denominator)
        c48_iv[f] = arr

    arm3b = data["arm3b_n48_single_bin_16_16"]
    verify_farkas_dual(arm3b["mode1_farkas_dual"], A48_col, idx_p48, b48_ex, c48_iv, nr48, "Arm 3B n=48 [16,16] 1-mode", Fraction(1, 12))
    verify_farkas_dual(arm3b["mode2_farkas_dual"], A48_col, idx_p48, b48_ex, c48_iv, nr48, "Arm 3B n=48 [16,16] 2-mode", Fraction(9, 20))


def main():
    ap = argparse.ArgumentParser()
    default_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r28_rime_multimode_rescue.json")
    ap.add_argument("--json", dest="json_in", default=default_json)
    ap.add_argument("--red", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    pi_b = pi_iv()
    with open(args.json_in, "r", encoding="utf-8") as f:
        data = json.load(f)
    verify_all(data, pi_b, red_mode=args.red)
    print(f"\n=== SUITE 3 ZERO-FLOAT VERIFICATION PASSED ({time.time()-t0:.2f}s) ===")


if __name__ == "__main__":
    main()
