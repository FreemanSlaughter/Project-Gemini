#!/usr/bin/env python3
"""Finite-degree F_3[T] Joint Additive-Multiplicative Witness and Gibbs Lab.

Pure Python 3 standard library (no pip packages required, RAM < 100 MiB).
Computes for monic 1-rough pairs (f, f + 1) of degree n in F_3[T]:
1. Exact factorization census (P_1, P_2, P_3, ..., Omega, derivative strata).
2. Positive-temperature Gibbs refrigerator 2*Z(t) - Z(2t) and twin-deleted
   red-witness control (from shared/MOONSHOT-NAPKIN-ARC2.md Part A.2).
3. Feasibility gap and dual witness separating twins from twin-deleted measures
   under multiplicative-only vs joint (multiplicative + derivative-fiber)
   moment constraints, plus a shuffled-derivative red-witness control.
"""

import argparse
import math
import random
from collections import Counter, defaultdict


def poly_trim(p):
    p = [c % 3 for c in p]
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def poly_deg(p):
    return len(p) - 1


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = (va + vb) % 3
    return poly_trim(out)


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = (va - vb) % 3
    return poly_trim(out)


def poly_mul(a, b):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] = (out[i + j] + ca * cb) % 3
    return poly_trim(out)


def poly_divmod(a, b):
    if not b:
        raise ZeroDivisionError("division by zero polynomial")
    a = list(a)
    db = len(b) - 1
    inv_lc = b[-1]  # in F_3, 1^-1 = 1 and 2^-1 = 2
    if len(a) - 1 < db:
        return (), poly_trim(a)
    q = [0] * (len(a) - db)
    for shift in range(len(a) - 1 - db, -1, -1):
        coef = (a[shift + db] * inv_lc) % 3
        if coef:
            q[shift] = coef
            for j in range(db + 1):
                a[shift + j] = (a[shift + j] - coef * b[j]) % 3
    return poly_trim(q), poly_trim(a)


def poly_mod(a, b):
    return poly_divmod(a, b)[1]


def poly_gcd(a, b):
    while b:
        a, b = b, poly_mod(a, b)
    if not a:
        return ()
    inv_lc = a[-1]
    return tuple((c * inv_lc) % 3 for c in a)


def poly_deriv(p):
    if len(p) <= 1:
        return ()
    return poly_trim([(i * p[i]) % 3 for i in range(1, len(p))])


def poly_is_squarefree(p):
    if not p:
        return False
    dp = poly_deriv(p)
    if not dp:
        return False
    return poly_deg(poly_gcd(p, dp)) == 0


def monic_polys_of_deg(d):
    if d == 0:
        return [(1,)]
    out = []
    total = 3 ** d
    for x in range(total):
        coeffs = []
        v = x
        for _ in range(d):
            coeffs.append(v % 3)
            v //= 3
        coeffs.append(1)
        out.append(tuple(coeffs))
    return out


def irreducibles_up_to(max_d):
    irreds = {}
    all_irreds = []
    for d in range(1, max_d + 1):
        irreds[d] = []
        for p in monic_polys_of_deg(d):
            divisible = False
            for q in all_irreds:
                if poly_deg(q) * 2 > d:
                    break
                if not poly_mod(p, q):
                    divisible = True
                    break
            if not divisible:
                irreds[d].append(p)
                all_irreds.append(p)
    return irreds, all_irreds


def factor_monic(p, small_irreds):
    """Return list of (prime_poly, mult) with primes sorted by (deg, poly)."""
    rem = p
    factors = []
    for q in small_irreds:
        dq = poly_deg(q)
        if dq * 2 > poly_deg(rem):
            break
        mult = 0
        while not poly_mod(rem, q):
            rem, _ = poly_divmod(rem, q)
            mult += 1
        if mult:
            factors.append((q, mult))
    if poly_deg(rem) > 0:
        factors.append((rem, 1))
    return factors


def classify_deriv_stratum(fp, small_irreds):
    """Classify nonzero f' into coarse derivative strata over F_3[T]."""
    if not fp:
        return "zero"
    inv_lc = fp[-1]
    monic_fp = tuple((c * inv_lc) % 3 for c in fp)
    facs = factor_monic(monic_fp, small_irreds)
    odd_deg = sum(poly_deg(q) for q, e in facs if e % 2 == 1)
    rad_deg = sum(poly_deg(q) for q, _ in facs)
    if all(e == 1 for _, e in facs):
        return "sqfree"
    if odd_deg == 0:
        return "square"
    if odd_deg == 1:
        return "lin_sq"
    return f"odd{odd_deg}_rad{rad_deg}"


def enumerate_1rough_pairs(n):
    """Enumerate all monic deg-n f in F_3[T] with f == 1 mod (T^3 - T)."""
    assert n >= 3
    irreds_by_d, all_irreds = irreducibles_up_to(n // 2)
    t3_minus_t = (0, 2, 0, 1)  # -T + T^3
    pairs = []
    for q in monic_polys_of_deg(n - 3):
        f = poly_add((1,), poly_mul(t3_minus_t, q))
        f1 = poly_add(f, (1,))
        fac_f = factor_monic(f, all_irreds)
        fac_f1 = factor_monic(f1, all_irreds)
        om_f = sum(e for _, e in fac_f)
        om_f1 = sum(e for _, e in fac_f1)
        sqf_f = all(e == 1 for _, e in fac_f)
        sqf_f1 = all(e == 1 for _, e in fac_f1)
        fp = poly_deriv(f)
        stratum = classify_deriv_stratum(fp, all_irreds)
        pairs.append(
            {
                "f": f,
                "f1": f1,
                "fac_f": fac_f,
                "fac_f1": fac_f1,
                "omega_f": om_f,
                "omega_f1": om_f1,
                "D": om_f + om_f1 - 2,
                "is_twin": (om_f == 1 and om_f1 == 1),
                "both_sqfree": (sqf_f and sqf_f1),
                "deriv": fp,
                "stratum": stratum,
                "div_f": {p for p, _ in fac_f},
                "div_f1": {p for p, _ in fac_f1},
            }
        )
    return pairs, irreds_by_d


def min_dist_to_hull(target, points, steps=1200):
    """Frank-Wolfe distance from target vector to convex hull of points.

    Returns (dist, weights, separating_normal) where normal = target - proj
    satisfies normal . target - max_{x in points} normal . x > 0 iff target
    lies strictly outside the convex hull of points.
    """
    m = len(points)
    dim = len(target)
    if m == 0:
        return float("inf"), [], list(target)

    # Initialize at closest vertex
    best_i = 0
    best_d2 = float("inf")
    for i, pt in enumerate(points):
        d2 = sum((pt[j] - target[j]) ** 2 for j in range(dim))
        if d2 < best_d2:
            best_d2 = d2
            best_i = i

    weights = [0.0] * m
    weights[best_i] = 1.0
    x = list(points[best_i])

    for _ in range(steps):
        # Gradient of 0.5 ||x - target||^2 is g = x - target
        g = [x[j] - target[j] for j in range(dim)]
        # Minimize g . pt over vertices
        s_idx = 0
        s_val = float("inf")
        for i, pt in enumerate(points):
            dot = sum(g[j] * pt[j] for j in range(dim))
            if dot < s_val:
                s_val = dot
                s_idx = i
        s_pt = points[s_idx]
        d = [s_pt[j] - x[j] for j in range(dim)]
        gap = -sum(g[j] * d[j] for j in range(dim))
        if gap <= 1e-12:
            break
        dd = sum(v * v for v in d)
        if dd <= 1e-15:
            break
        alpha = min(1.0, max(0.0, gap / dd))
        for i in range(m):
            weights[i] *= (1.0 - alpha)
        weights[s_idx] += alpha
        for j in range(dim):
            x[j] += alpha * d[j]

    normal = [target[j] - x[j] for j in range(dim)]
    dist = math.sqrt(sum(v * v for v in normal))
    t_val = sum(normal[j] * target[j] for j in range(dim))
    max_s0 = max(sum(normal[j] * pt[j] for j in range(dim)) for pt in points)
    margin = t_val - max_s0
    return dist, margin, normal


def build_feature_vectors(pairs, irreds_by_d, max_div_deg, include_deriv=False, include_cross=False, shuffle_seed=None):
    """Build observable feature vectors for each pair in S."""
    div_primes = []
    for d in range(2, max_div_deg + 1):
        div_primes.extend(irreds_by_d.get(d, []))

    strata = sorted({p["stratum"] for p in pairs})
    pair_strata = [p["stratum"] for p in pairs]
    if shuffle_seed is not None:
        rng = random.Random(shuffle_seed)
        rng.shuffle(pair_strata)

    names = []
    for q in div_primes:
        names.append(f"div_f:{q}")
        names.append(f"div_f1:{q}")
    if include_deriv:
        for st in strata:
            names.append(f"stratum:{st}")
    if include_cross:
        for q in div_primes:
            for st in strata:
                names.append(f"cross_f:{q}:{st}")
                names.append(f"cross_f1:{q}:{st}")

    vecs = []
    for idx, rec in enumerate(pairs):
        st_cur = pair_strata[idx]
        v = []
        for q in div_primes:
            v.append(1.0 if q in rec["div_f"] else 0.0)
            v.append(1.0 if q in rec["div_f1"] else 0.0)
        if include_deriv:
            for st in strata:
                v.append(1.0 if st_cur == st else 0.0)
        if include_cross:
            for q in div_primes:
                in_f = 1.0 if q in rec["div_f"] else 0.0
                in_f1 = 1.0 if q in rec["div_f1"] else 0.0
                for st in strata:
                    is_st = 1.0 if st_cur == st else 0.0
                    v.append(in_f * is_st)
                    v.append(in_f1 * is_st)
        vecs.append(v)
    return names, vecs


def run_gibbs_check(pairs):
    print("  Gibbs refrigerator 2*Z(t) - Z(2t) and Fano factor F(s) = V(s)/m(s) on 1-rough pairs:")
    n_twins = sum(1 for p in pairs if p["is_twin"])
    non_twins = [p for p in pairs if not p["is_twin"]]
    for t in (0.05, 0.10, 0.20, 0.35, 0.50, 1.00):
        z_t = sum(t ** p["D"] for p in pairs)
        z_2t = sum((2 * t) ** p["D"] for p in pairs)
        m_t = sum(p["D"] * (t ** p["D"]) for p in pairs) / z_t if z_t else 0.0
        v_t = sum(((p["D"] - m_t) ** 2) * (t ** p["D"]) for p in pairs) / z_t if z_t else 0.0
        fano_t = v_t / m_t if m_t > 1e-12 else 0.0

        z_t_del = sum(t ** p["D"] for p in non_twins)
        z_2t_del = sum((2 * t) ** p["D"] for p in non_twins)
        m_del = sum(p["D"] * (t ** p["D"]) for p in non_twins) / z_t_del if z_t_del else 0.0
        v_del = sum(((p["D"] - m_del) ** 2) * (t ** p["D"]) for p in non_twins) / z_t_del if z_t_del else 0.0
        fano_del = v_del / m_del if m_del > 1e-12 else 0.0

        floor_all = 2 * z_t - z_2t
        floor_del = 2 * z_t_del - z_2t_del
        ratio = z_2t / z_t if z_t else 0.0
        print(
            f"    t={t:.2f}: Z(2t)/Z(t)={ratio:.4f}, 2Z-Z2={floor_all:+.2f} (del={floor_del:+.2f}), "
            f"m={m_t:.3f} F={fano_t:.3f} | del: m={m_del:.3f} F={fano_del:.3f} (twins={n_twins})"
        )


def analyze_degree(n, max_div_deg):
    print(f"\n=== F_3[T] 1-Rough Pair Lab: degree n={n}, max_div_deg={max_div_deg} ===")
    pairs, irreds_by_d = enumerate_1rough_pairs(n)
    total = len(pairs)
    twins = [p for p in pairs if p["is_twin"]]
    non_twins_idx = [i for i, p in enumerate(pairs) if not p["is_twin"]]
    print(f"  Total 1-rough pairs: {total}, Twins: {len(twins)}, Non-twins: {len(non_twins_idx)}")

    by_stratum = defaultdict(lambda: [0, 0])
    for p in pairs:
        by_stratum[p["stratum"]][0] += 1
        if p["is_twin"]:
            by_stratum[p["stratum"]][1] += 1
    print("  By derivative stratum (total, twins):")
    for st, (cnt, tw) in sorted(by_stratum.items()):
        print(f"    {st:<16}: total={cnt:<4} twins={tw}")

    run_gibbs_check(pairs)

    configs = [
        ("mult_only", False, False, None),
        ("mult+deriv", True, False, None),
        ("mult+deriv+cross", True, True, None),
        ("RED_shuffled_deriv+cross", True, True, 20261215),
    ]
    print("  Counterfeit twin-deleted hull separation (margin > 0 => dual witness separates twins!):")
    for label, inc_d, inc_c, seed in configs:
        names, vecs = build_feature_vectors(
            pairs, irreds_by_d, max_div_deg, include_deriv=inc_d, include_cross=inc_c, shuffle_seed=seed
        )
        dim = len(names)
        if dim == 0:
            continue
        target = [sum(v[j] for v in vecs) / total for j in range(dim)]
        s0_pts = [vecs[i] for i in non_twins_idx]
        dist, margin, normal = min_dist_to_hull(target, s0_pts)
        status = "SEPARATED (WITNESS EXISTS)" if margin > 1e-6 else "COUNTERFEIT FEASIBLE"
        print(f"    {label:<26}: dim={dim:<4} dist={dist:.5f} margin={margin:+.6f} -> {status}")
        if margin > 1e-6:
            top = sorted(range(dim), key=lambda j: abs(normal[j]), reverse=True)[:5]
            top_str = ", ".join(f"{names[j]}={normal[j]:+.4f}" for j in top)
            print(f"      top dual weights: {top_str}")


def main():
    parser = argparse.ArgumentParser(description="F_3[T] Joint Witness and Gibbs Lab")
    parser.add_argument("--degrees", default="5,7,8", help="Comma-separated degrees to inspect")
    parser.add_argument("--max-div-deg", type=int, default=2, help="Max prime divisor degree in V_mult")
    args = parser.parse_args()
    for part in args.degrees.split(","):
        n = int(part.strip())
        analyze_degree(n, args.max_div_deg)


if __name__ == "__main__":
    main()
