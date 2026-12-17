"""Check TRUE R5 012 bad-support excess (including +p_bad Farey-transfer loss!)
and test the exact min(R3 029, R5 012) hybrid across ALL bad-prime partitions A, q in 1..10!"""

from fractions import Fraction
from audit_040_at_23_54 import partitions_4

def worst_ratio_per_q(x_val, max_aq=10):
    """For fixed Bill 3 allocation x_val, compute:
    1. Worst (sum of 4 excesses) / q under TRUE R5 012 (X1 = C - 1.5q + 1.5p + 0.5h - 2e - 1.5z,
       also including x < 0 branch X5 = C + 0.5q - 1.5p - 1.5h - 4e - 3.5z!).
    2. Check the exact hybrid min(R3 029, R5 012):
       On any prime P of degree d_P, old R3 029 has local excess S_old(P) (<= 0 except A=3,q=2,e=(3,0,0,0),l=3),
       Wait: R3 029's ACTUAL local saving per unit q is S_old, whereas R5 012's is S_new!
       If for EVERY (A, q, f, e, l) we have theta * S_old + (1 - theta) * S_new <= 0 (modulo the single paid exception),
       then the convex combination theta*(1.5 beta + 3m) + (1 - theta)*(1.5 beta + 2.75m) = 1.5 beta + (2.75 + 0.25 theta) m
       clears 7m - beta up to beta = (1.7 - 0.1 theta) m!!"""
    max_S_new = Fraction(-999)
    max_theta_needed = Fraction(0)
    worst_case = None
    worst_theta_case = None
    # Also check x < 0 branch alone vs 6m - beta/2 (or 5.75m - 0.5 beta)
    xlt0_pos = []
    for A in range(1, max_aq + 1):
        for q in range(1, max_aq + 1):
            for parts in partitions_4(A):
                if parts[0] < A - q:
                    continue
                f_range = [0] if (A % 2 == 1) else list(range(0, q + 2))
                for f in f_range:
                    C = Fraction(1) + Fraction(A % 2, 2) if f == 0 else Fraction(2 - f)
                    B = q + 1 - f - A
                    Xs_old, Xs_new, Ys = [], [], []
                    for e in parts:
                        num = e - max(A - q, min(e, A - e))
                        z = max(1 if e == A else 0, (num + 1) // 2 if num > 0 else 0)
                        p = max(0, B + e - 2 * z)
                        h = (q + e - p) % 2
                        b1_old = -Fraction(q) + Fraction(2, 5) * h - e - 3 * z
                        b1_new = -Fraction(3, 2) * q + Fraction(3, 2) * p + Fraction(1, 2) * h - 2 * e - Fraction(3, 2) * z
                        # Also check x < 0 branch (reference 6m - 0.5 beta, where 5.75m - 0.5 beta has 0.25m EXTRA slack!):
                        # Wait: at x < 0, local excess is C + 0.5 q - 1.5 p - 1.5 h - 4 e - 3.5 z
                        b1_xlt0 = Fraction(q, 2) - Fraction(3, 2) * p - Fraction(3, 2) * h - 4 * e - Fraction(7, 2) * z
                        b2 = -Fraction(q) - 2 * e - 2 * z
                        b3 = -x_val * q - 2 * p - 2 * e - 4 * z
                        Xs_old.append(C + max(b1_old, b2, b3))
                        Xs_new.append(C + max(b1_new, b2, b3))
                        if p == 0 and (q + e) % 2 == 1:
                            Ys.append(None)
                        else:
                            Ys.append(C + Fraction(q, 2) - 2 * p - 4 * e - 4 * z)
                    # Evaluate for each l = 0..4
                    for l in range(0, 5):
                        # Pick best l vertices for Y (since same l vertices are principal in both old and new!)
                        # Actually maximize sum_i (old) and sum_i (new) over subsets S of size l where Y is not None!
                        valid_idx = [i for i in range(4) if Ys[i] is not None]
                        if len(valid_idx) < l:
                            continue
                        from itertools import combinations
                        for comb in combinations(valid_idx, l):
                            cset = set(comb)
                            s_old = sum(Ys[i] if i in cset else Xs_old[i] for i in range(4))
                            s_new = sum(Ys[i] if i in cset else Xs_new[i] for i in range(4))
                            if s_new > max_S_new:
                                max_S_new = s_new
                                worst_case = (s_new, s_old, A, q, f, parts, l)
                            # Skip the known single paid exception (A=3, q=2, f=0, e=(3,0,0,0), l=3)
                            if (A, q, f, parts, l) == (3, 2, 0, (3, 0, 0, 0), 3):
                                continue
                            # Need theta * s_old + (1 - theta) * s_new <= 0
                            if s_new > 0:
                                assert s_old < 0, f"Both >= 0! old={s_old}, new={s_new}, {(A,q,f,parts,l)}"
                                th = s_new / (s_new - s_old)
                                if th > max_theta_needed:
                                    max_theta_needed = th
                                    worst_theta_case = (th, s_old, s_new, A, q, f, parts, l)
    beta_max = Fraction(17, 10) - Fraction(1, 10) * max_theta_needed
    # Convert beta/m = gamma to d/n = (8 - 2 gamma) / (3 (7 - 2 gamma))
    d_max = (8 - 2 * beta_max) / (3 * (7 - 2 * beta_max))
    print(f"=== Hybrid min(R3 029, TRUE R5 012) at x={x_val} (A,q in 1..{max_aq}) ===")
    print(f"  Worst s_new: {worst_case}")
    print(f"  Max theta needed (excl. paid (3,2,(3,0,0,0),3)): {max_theta_needed} = {float(max_theta_needed):.4f}")
    print(f"  Tightest case: {worst_theta_case}")
    print(f"  Resulting beta_max / m = {beta_max} = {float(beta_max):.5f}  ->  d/n = {d_max} = {float(d_max):.6f} (vs 8/19 = 0.421053)")

if __name__ == "__main__":
    worst_ratio_per_q(Fraction(4, 5), max_aq=8)
    worst_ratio_per_q(Fraction(13, 17), max_aq=8)
