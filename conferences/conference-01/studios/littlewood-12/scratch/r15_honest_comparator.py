#!/usr/bin/env python3
"""Round 15 Honest Comparator:
Compares EVERY unified architectural stack across:
  (A) Continuity verify_paper_07/10/11 metric with honest g >= 2 (matching Taskforce B Table 1.8)
  (B) Zero-hidden-B explicit-(K, W, m_ball, N_0, N_aux) metric (billing every power of B in D_*)
"""
import math

def log2_smolyak_d(n, d, log2_y):
    """Paper 10 Smolyak Tier 3 window cost (beta = 1): N_G * |S_{q,d}| ~ (2 log2(2Y) + 2 log2 n)^d * (q-d+1)...
    Use Paper 10/11 exact beta_d = 1.0 (d * log2(n)) for continuity, plus exact Smolyak factor."""
    # Paper 10: N_G = (2*(log2_y + log2 n))^d ~ (2n/d)^d -> (1/2) d log2 n,
    # Smolyak level q-d ~ log2(Lambda_0) -> |S| ~ (C * q / d)^d * ... ~ n^{d/2} -> total beta = 1.0
    return 1.0 * d * math.log2(n)

def log2_ball_vol(d, rad):
    return (0.5 * d * math.log2(math.pi)
            + d * math.log2(rad + 0.5 * math.sqrt(d))
            - math.lgamma(0.5 * d + 1.0) / math.log(2.0))

def eval_continuity_g2(n, alpha, shell_gd, extra_d, mode, char2=False, hex_nf=0.0, binom_slope=True, use_r2=True, use_radic=True, safe_g2=True):
    """Continuity metric matching verify_paper_07.py / Taskforce B R3 / Paper 10-11, with safe g>=2 option."""
    best = 1e99
    best_cfg = None
    a_lo = math.ceil(math.sqrt(n)) if safe_g2 else max(4, int(0.35 * math.sqrt(n)))
    a_hi = min(n, int(2.5 * math.sqrt(n)) + 30)
    # For continuity with Taskforce B R3, test both fixed a0=ceil(sqrt(n)) and optimized a >= ceil(sqrt(n))
    for a_n in range(a_lo, a_hi + 1):
        d_lo = 2
        d_hi = a_n // 2 if safe_g2 else a_n
        if d_hi < d_lo:
            continue
        log2_b = n / a_n
        for d in range(d_lo, d_hi + 1):
            g_n = math.ceil(a_n / d)
            if safe_g2 and g_n < 2:
                continue
            log2_y = g_n * log2_b
            # Slope count: Paper 09 r = ceil(g/2), Paper 11 + 017 binomial = (2r + 2 + 1/16)^d
            r_w = math.ceil(g_n / 2) if g_n > 1 else 1
            slope_base = (2.0 * r_w + 2.0625) if binom_slope else (2.0 * r_w + 3.0)
            sl = d * math.log2(slope_base)
            # Outer cost: Paper 09 Thm 2.3 (O(a^2 B^2 log B) after outer collapse) vs Paper 07 (3 log2 B + 2 log2 a)
            q_outer = 2.0 * math.log2(a_n) + 2.0 * log2_b + math.log2(max(1.0, log2_b))
            br = max(0.0, a_n + d - 3.0)
            par = 0.0 if char2 else float(max(0, d - 2))
            nf_save = hex_nf * g_n * math.log2(24.0)

            if mode == "lem92":
                # R2 unary lemma:short (1 d ell) vs Paper 08 binary (2 d ell)
                lem_per_dl = 1.0 if use_r2 else 2.0
                k_rec = math.log2(3.0) / math.log2(5.0 / 3.0) if use_r2 else math.log2(4.0) / math.log2(5.0 / 3.0)
                base_l2b0 = math.log2(400.0 * n * n)
                ks = [1]
                if use_radic:
                    ell0 = math.ceil(math.log(max(4.0, base_l2b0)) / math.log(5.0 / 3.0))
                    k_free = max(1, int(math.floor((5.0 / 3.0) ** ell0 - base_l2b0 + 1.0)))
                    ks = sorted(set([1, 2, 4, k_free]))
                for k in ks:
                    l2b0 = base_l2b0 + (k - 1) + math.log2(1.0 + (d * k) / float(n))
                    ell = math.ceil(math.log(max(4.0, l2b0)) / math.log(5.0 / 3.0))
                    rank_s = a_n + (shell_gd * g_n + extra_d) * d + lem_per_dl * d * ell
                    ng_per_d = 1.0 + 2.0 * math.ceil((log2_y + math.log2(n)) / float(k))
                    win = d * math.log2(ng_per_d) + k_rec * d * math.log2(max(4.0, l2b0))
                    tot = alpha * log2_y - nf_save + win + q_outer + br + sl + par + 4.0 * rank_s
                    if tot < best:
                        best = tot
                        best_cfg = (a_n, d, g_n, k, ell)
            elif mode == "smolyak":
                # Paper 10 Smolyak (beta = 1.0, ZERO lemma:short!)
                rank_s = a_n + (shell_gd * g_n + extra_d) * d
                win = 1.0 * d * math.log2(n)
                tot = alpha * log2_y - nf_save + win + q_outer + br + sl + par + 4.0 * rank_s
                if tot < best:
                    best = tot
                    best_cfg = (a_n, d, g_n, 0, 0)
            elif mode == "mball_g2":
                # Tier 3 physical m-ball with G2 optimal triple (1/2, 7/2, 1/2)
                rank_s = a_n + (shell_gd * g_n + extra_d) * d
                rad_m = (4.0 * n) / math.sqrt(56.0 / 15.0)
                win = d * math.log2(2.0 * log2_y + 2.0 * math.log2(n)) + log2_ball_vol(d, rad_m)
                tot = alpha * log2_y - nf_save + win + q_outer + br + sl + par + 4.0 * rank_s
                if tot < best:
                    best = tot
                    best_cfg = (a_n, d, g_n, 0, 0)
    return best, best_cfg

def eval_zero_hidden_B(n, tier, mode, char2=False, safe_g2=False):
    """100% Zero-Hidden-B Explicit Metric:
    Bills EVERY power of B in K, W, m_ball, N_0, L'_ball, N_aux explicitly!
      K ~ B^2 Y^2
      Tier 1   (alpha=6,  B_exp=8  in N_0*N_aux = B^4*B^4, shell_gd=8, extra_d=2, hex_nf=2)
      Tier 1.5 (alpha=8,  B_exp=8  in N_0*N_aux,           shell_gd=4, extra_d=2, hex_nf=0)
      Tier 1.6 (alpha=9,  B_exp=15 in N_0*L_top*N_aux,     shell_gd=2, extra_d=4, hex_nf=1)
      Tier 1.75(alpha=10, B_exp=15 in N_0*L_top*N_aux,     shell_gd=1, extra_d=4, hex_nf=0)
      Tier 2/3 (alpha=12, B_exp=15 in N_0*L_ball*N_aux,    shell_gd=0, extra_d=4, hex_nf=0)
    Plus q_outer = 2 log2 B + 2 log2 a + log2(log2 B) (Paper 09 outer collapse).
    """
    specs = {
        "T1":   (6.0,  11.0, 8.0, 2.0, 2.0),
        "T1.5": (8.0,  11.0, 4.0, 2.0, 0.0),
        "T1.6": (9.0,  15.0, 2.0, 4.0, 1.0),
        "T1.75":(10.0, 15.0, 1.0, 4.0, 0.0),
        "T2/3": (12.0, 15.0, 0.0, 4.0, 0.0),
    }
    alpha, b_exp, shell_gd, extra_d, hex_nf = specs[tier]
    best = 1e99
    best_cfg = None
    a_lo = max(4, int(0.5 * math.sqrt(n)))
    a_hi = min(n, int(4.5 * math.sqrt(n)) + 40)
    for a_n in range(a_lo, a_hi + 1):
        d_hi = a_n // 2 if safe_g2 else a_n
        if d_hi < 2:
            continue
        log2_b = n / a_n
        for d in range(2, d_hi + 1):
            g_n = math.ceil(a_n / d)
            if safe_g2 and g_n < 2:
                continue
            log2_y = g_n * log2_b
            r_w = math.ceil(g_n / 2) if g_n > 1 else 1
            sl = d * math.log2(2.0 * r_w + 2.0625)
            q_outer = 2.0 * math.log2(a_n) + 2.0 * log2_b + math.log2(max(1.0, log2_b))
            br = max(0.0, a_n + d - 3.0)
            par = 0.0 if char2 else float(max(0, d - 2))
            nf_save = hex_nf * g_n * math.log2(24.0)
            if mode == "smolyak":
                rank_s = a_n + (shell_gd * g_n + extra_d) * d
                win = 1.0 * d * math.log2(n)
                tot = alpha * log2_y + b_exp * log2_b - nf_save + win + q_outer + br + sl + par + 4.0 * rank_s
                if tot < best:
                    best = tot
                    best_cfg = (a_n, d, g_n)
            elif mode == "lem92":
                k_rec = math.log2(3.0) / math.log2(5.0 / 3.0)
                base_l2b0 = math.log2(400.0 * n * n)
                ell0 = math.ceil(math.log(max(4.0, base_l2b0)) / math.log(5.0 / 3.0))
                k_free = max(1, int(math.floor((5.0 / 3.0) ** ell0 - base_l2b0 + 1.0)))
                for k in sorted(set([1, 2, 4, k_free])):
                    l2b0 = base_l2b0 + (k - 1) + math.log2(1.0 + (d * k) / float(n))
                    ell = math.ceil(math.log(max(4.0, l2b0)) / math.log(5.0 / 3.0))
                    rank_s = a_n + (shell_gd * g_n + extra_d) * d + 1.0 * d * ell
                    ng_per_d = 1.0 + 2.0 * math.ceil((log2_y + math.log2(n)) / float(k))
                    win = d * math.log2(ng_per_d) + k_rec * d * math.log2(max(4.0, l2b0))
                    tot = alpha * log2_y + b_exp * log2_b - nf_save + win + q_outer + br + sl + par + 4.0 * rank_s
                    if tot < best:
                        best = tot
                        best_cfg = (a_n, d, g_n, k, ell)
    return best, best_cfg

def find_cross(fn, lo=64, hi=40000):
    while hi - lo > 32:
        mid = ((lo + hi) // 2 // 32) * 32
        val, _ = fn(mid)
        if val <= mid / 2.0:
            hi = mid
        else:
            lo = mid
    return hi

print("=== (A) CONTINUITY METRIC (honest g >= 2, a >= ceil(sqrt(n)), Paper 09 outer + G1 + R1 + R2 + Smolyak + binomial) ===")
cont_cases = [
    ("T3 Smolyak + G1 + binom (UNCONSTR g>=1, Paper 11+017)", lambda n: eval_continuity_g2(n, 12.0, 0.0, 4.0, "smolyak", False, 0.0, True, False, False, False)),
    ("T3 Smolyak + G1 + binom (safe g>=2, odd)",              lambda n: eval_continuity_g2(n, 12.0, 0.0, 4.0, "smolyak", False, 0.0, True, False, False, True)),
    ("T3 Smolyak + G1 + binom (safe g>=2, char2)",            lambda n: eval_continuity_g2(n, 12.0, 0.0, 4.0, "smolyak", True,  0.0, True, False, False, True)),
    ("T1.75 (BZ)^h + Smolyak + G1 + binom (g>=2, odd)",       lambda n: eval_continuity_g2(n, 10.0, 1.0, 4.0, "smolyak", False, 0.0, True, False, False, True)),
    ("T1.6 k-hex + Smolyak + G1 + R1 + binom (g>=2, odd)",    lambda n: eval_continuity_g2(n,  9.0, 2.0, 4.0, "smolyak", False, 1.0, True, False, False, True)),
    ("T1.6 k-hex + Smolyak + G1 + R1 + binom (g>=2, char2)",  lambda n: eval_continuity_g2(n,  9.0, 2.0, 4.0, "smolyak", True,  1.0, True, False, False, True)),
    ("T1.5 (BZ)^h + Smolyak + G1 + binom (g>=2, odd)",        lambda n: eval_continuity_g2(n,  8.0, 4.0, 2.0, "smolyak", False, 0.0, True, False, False, True)),
    ("T1 hex + Smolyak + G1 + R1 + binom (g>=2, odd)",        lambda n: eval_continuity_g2(n,  6.0, 8.0, 2.0, "smolyak", False, 2.0, True, False, False, True)),
    ("T1.75 (BZ)^h + R2 unary + G1 + G6 + binom (g>=2)",      lambda n: eval_continuity_g2(n, 10.0, 1.0, 4.0, "lem92",   False, 0.0, True, True,  True,  True)),
    ("T1.6 k-hex + R2 unary + G1 + R1 + G6 + binom (g>=2)",   lambda n: eval_continuity_g2(n,  9.0, 2.0, 4.0, "lem92",   False, 1.0, True, True,  True,  True)),
    ("T1 hex + R2 unary + G1 + R1 + G6 + binom (g>=2)",       lambda n: eval_continuity_g2(n,  6.0, 8.0, 2.0, "lem92",   False, 2.0, True, True,  True,  True)),
    ("T3 m-ball + G1 + G2 + binom (g>=2, odd)",               lambda n: eval_continuity_g2(n, 12.0, 0.0, 4.0, "mball_g2",False, 0.0, True, False, False, True)),
]
for label, fn in cont_cases:
    cr = find_cross(fn)
    v256, c256 = fn(256)
    v2k, c2k = fn(2048)
    v16k, c16k = fn(16384)
    print(f"  {label:56s} | cross={cr:6d}b | 256:{v256:6.1f} {c256[:3]} | 2k:{v2k:6.1f} | 16k:{v16k:6.1f}")

print("\n=== (B) ZERO-HIDDEN-B EXPLICIT-(K, W, m_ball, N_0, N_aux) METRIC (unconstrained g>=1!) ===")
zhb_cases = [
    ("T2/3 Smolyak + G1 + binom (zero-hidden-B, odd)",        lambda n: eval_zero_hidden_B(n, "T2/3",  "smolyak", False, False)),
    ("T2/3 Smolyak + G1 + binom (zero-hidden-B, char2)",      lambda n: eval_zero_hidden_B(n, "T2/3",  "smolyak", True,  False)),
    ("T1.75 (BZ)^h + Smolyak + G1 + binom (zero-hidden-B)",   lambda n: eval_zero_hidden_B(n, "T1.75", "smolyak", False, False)),
    ("T1.6 k-hex + Smolyak + G1 + R1 + binom (zero-hidden-B)",lambda n: eval_zero_hidden_B(n, "T1.6",  "smolyak", False, False)),
    ("T1.6 k-hex + Smolyak + G1 + R1 + binom (z-h-B, char2)", lambda n: eval_zero_hidden_B(n, "T1.6",  "smolyak", True,  False)),
    ("T1.5 (BZ)^h + Smolyak + G1 + binom (zero-hidden-B)",    lambda n: eval_zero_hidden_B(n, "T1.5",  "smolyak", False, False)),
    ("T1 hex + Smolyak + G1 + R1 + binom (zero-hidden-B)",    lambda n: eval_zero_hidden_B(n, "T1",    "smolyak", False, False)),
    ("T1 hex + Smolyak + G1 + R1 + binom (z-h-B, char2)",     lambda n: eval_zero_hidden_B(n, "T1",    "smolyak", True,  False)),
    ("T1.6 k-hex + R2 unary + G1 + R1 + G6 (zero-hidden-B)",  lambda n: eval_zero_hidden_B(n, "T1.6",  "lem92",   False, False)),
    ("T1.5 (BZ)^h + R2 unary + G1 + G6 (zero-hidden-B)",      lambda n: eval_zero_hidden_B(n, "T1.5",  "lem92",   False, False)),
    ("T1 hex + R2 unary + G1 + R1 + G6 (zero-hidden-B)",      lambda n: eval_zero_hidden_B(n, "T1",    "lem92",   False, False)),
    ("T1 hex + R2 unary + G1 + R1 + G6 (z-h-B, char2)",       lambda n: eval_zero_hidden_B(n, "T1",    "lem92",   True,  False)),
]
for label, fn in zhb_cases:
    cr = find_cross(fn)
    v256, c256 = fn(256)
    v2k, c2k = fn(2048)
    v16k, c16k = fn(16384)
    print(f"  {label:56s} | cross={cr:6d}b | 256:{v256:6.1f} {c256[:3]} | 2k:{v2k:6.1f} | 16k:{v16k:6.1f}")
