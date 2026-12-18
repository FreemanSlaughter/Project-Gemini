#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction verifier for the Round 25 3-arm
Odd-Pouly Spectral Hierarchy certificate (r25_pouly_r3_r5_hierarchy.json):
  - Arm 1 (n=23, m=11, full strict-half BV, unbounded a >= 0): exact QQ dual 23*R(3) <= -1/50 < 0.
  - Arm 2 (n=25, m=12, full strict-half BV, unbounded a >= 0): exact 272x272 QQ primal vertex
    (a >= 0, 272/272 BV eqs == 0) certifying 25*R(3) >= +19/100 > 0.
  - Arm 3 (n=23, m=10, M = 2, simultaneous BV=0, Chowla=0, R(1)=0): two exact QQ duals proving
    23*R(3) <= -13/10 < -1 AND 23*R(5) <= -69/10 < -6.
  - Three built-in failing red controls (`--red1`, `--red2`, `--red3`) that MUST exit 1.
"""
import json
import math
import os
import sys
from fractions import Fraction


def partitions(n: int, max_part: int = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def z_L(L):
    c = {}
    p = 1
    for x in L:
        p *= x
        c[x] = c.get(x, 0) + 1
    for v in c.values():
        p *= math.factorial(v)
    return p


def mult_B_in_L(B, L):
    cB = {}
    for x in B:
        cB[x] = cB.get(x, 0) + 1
    cL = {}
    for x in L:
        cL[x] = cL.get(x, 0) + 1
    pr = 1
    for x, k in cB.items():
        if cL.get(x, 0) < k:
            return 0
        pr *= math.comb(cL[x], k)
    return pr


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**18):
    return Fraction((lo.numerator * scale) // lo.denominator, scale), Fraction(-((-(hi.numerator * scale)) // hi.denominator), scale)


def pi_iv(n_terms: int = 24):
    def atan_iv(m: int, nt: int):
        m2 = m * m
        p = Fraction(1, m)
        s = Fraction(0)
        for j in range(nt):
            t = p / (2 * j + 1)
            s = s + t if (j % 2 == 0) else s - t
            p /= m2
        rem = p / (2 * nt + 1)
        return s - rem, s + rem
    a5_lo, a5_hi = atan_iv(5, n_terms)
    a239_lo, a239_hi = atan_iv(239, n_terms // 2)
    return outward_round(16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo, 10**24)


def sin_iv_point(x: Fraction, n_terms: int = 22):
    x2 = x * x
    term = x
    s = Fraction(0)
    for k in range(n_terms):
        s = s + term if (k % 2 == 0) else s - term
        term = term * x2 / ((2 * k + 2) * (2 * k + 3))
    rem = abs(term)
    return s - rem, s + rem


def pouly_iv_table(parts, n: int, j: int, pi_b):
    p_lo, p_hi = pi_b
    hp_lo, hp_hi = p_lo / 2, p_hi / 2
    s_cache = {}
    for x in range(1, n + 1):
        a_lo = Fraction(j * x, 4 * n) * p_lo
        a_hi = Fraction(j * x, 4 * n) * p_hi
        s1_lo, s1_hi = sin_iv_point(a_lo, 22)
        s2_lo, s2_hi = sin_iv_point(a_hi, 22)
        lo = min(s1_lo, s2_lo)
        hi = max(s1_hi, s2_hi)
        if a_lo <= hp_hi and a_hi >= hp_lo:
            hi = Fraction(1)
        s_cache[x] = outward_round(lo, hi, 10**18)
    out = []
    for L in parts:
        if len(L) % 2 == 1:
            out.append((Fraction(0), Fraction(0)))
            continue
        m = len(L) // 2
        plo, phi = Fraction(1), Fraction(1)
        for x in L:
            slo, shi = s_cache[x]
            cands = (plo * slo, plo * shi, phi * slo, phi * shi)
            plo, phi = outward_round(min(cands), max(cands), 10**18)
        scale = Fraction(n, z_L(L)) * ((-4) ** m)
        out.append((scale * plo, scale * phi) if scale >= 0 else (scale * phi, scale * plo))
    return out


def verify(data: dict) -> None:
    pi_b = pi_iv(24)

    # Arm 1: n=23, m=11 unbounded dual
    a1 = data["arm1_n23_m11_unb_R3_dual"]
    parts23 = list(partitions(23))
    w23 = [Fraction(1, z_L(L)) for L in parts23]
    assert sum(w23) == Fraction(1)
    prefs23_11 = [()]
    for s in range(1, 12):
        prefs23_11.extend(partitions(s))
    c3_23 = pouly_iv_table(parts23, 23, 3, pi_b)
    y1 = [Fraction(*q) for q in a1["y"]]
    assert len(y1) == len(prefs23_11)
    ub1 = y1[0] * w23[0]
    for i in range(1, len(parts23)):
        L = parts23[i]
        tot = y1[0]
        for r in range(1, len(prefs23_11)):
            mu = mult_B_in_L(prefs23_11[r], L)
            if mu:
                tot += y1[r] * mu
        val = w23[i] * tot
        assert val >= c3_23[i][1], f"Arm 1 dual violated at partition {L}"
        ub1 += val - c3_23[i][0]
    t1 = Fraction(*a1["target_ub"])
    assert ub1 < t1, f"Arm 1 ub {ub1} >= {t1}"
    print(f"[GREEN] Arm 1 (n=23, m=11, unb, 1254/1254 duals): 23*R(3) <= {float(ub1):.10f} < {t1}")

    # Arm 2: n=25, m=12 unbounded primal
    a2 = data["arm2_n25_m12_unb_R3_primal"]
    parts25 = list(partitions(25))
    w25 = [Fraction(1, z_L(L)) for L in parts25]
    assert sum(w25) == Fraction(1)
    prefs25_12 = [()]
    for s in range(1, 13):
        prefs25_12.extend(partitions(s))
    f2 = [Fraction(-1)] * len(parts25)
    for col, ns, ds in a2["basic_entries"]:
        fv = Fraction(int(ns), int(ds))
        assert fv >= Fraction(-1), f"Arm 2 a(L) < 0 at col {col}"
        f2[int(col)] = fv
    assert f2[0] == Fraction(-1)
    for r, B in enumerate(prefs25_12):
        s_bv = sum(w25[i] * (1 if r == 0 else mult_B_in_L(B, parts25[i])) * f2[i] for i in range(len(parts25)))
        assert s_bv == Fraction(0), f"Arm 2 BV row {r} ({B}) nonzero!"
    c3_25 = pouly_iv_table(parts25, 25, 3, pi_b)
    lb2 = Fraction(0)
    for i in range(1, len(parts25)):
        fi = f2[i]
        clo, chi = c3_25[i]
        lb2 += fi * clo if fi >= 0 else fi * chi
    t2 = Fraction(*a2["target_lb"])
    assert lb2 > t2, f"Arm 2 lb {lb2} <= {t2}"
    print(f"[GREEN] Arm 2 (n=25, m=12, unb, 272/272 BV == 0): 25*R(3) >= {float(lb2):.10f} > {t2}")

    # Arm 3: n=23, m=10, M=2, BV=0 + Chowla=0 + R(1)=0 -> R(3) <= -13/10 & R(5) <= -69/10
    a3 = data["arm3_n23_m10_M2_sim_R3_R5_duals"]
    prefs23_10 = [()]
    for s in range(1, 11):
        prefs23_10.extend(partitions(s))
    lam23 = [(-1) ** len(L) for L in parts23]
    c1_23 = pouly_iv_table(parts23, 23, 1, pi_b)
    c5_23 = pouly_iv_table(parts23, 23, 5, pi_b)
    for tag, c_iv in (("R3", c3_23), ("R5", c5_23)):
        y_bv = [Fraction(*q) for q in a3[f"{tag}_y_bv"]]
        y_ch = Fraction(*a3[f"{tag}_y_ch"])
        y_r1 = Fraction(*a3[f"{tag}_y_r1"])
        assert len(y_bv) == len(prefs23_10)
        ub = y_bv[0] * w23[0] - y_ch * w23[0]
        for i in range(1, len(parts23)):
            L = parts23[i]
            tot = y_bv[0] + y_ch * lam23[i]
            for r in range(1, len(prefs23_10)):
                mu = mult_B_in_L(prefs23_10[r], L)
                if mu:
                    tot += y_bv[r] * mu
            base = w23[i] * tot
            c1_lo, c1_hi = c1_23[i]
            r1_lo = y_r1 * c1_lo if y_r1 >= 0 else y_r1 * c1_hi
            r1_hi = y_r1 * c1_hi if y_r1 >= 0 else y_r1 * c1_lo
            d_lo = c_iv[i][0] - (base + r1_hi)
            d_hi = c_iv[i][1] - (base + r1_lo)
            ub += max(abs(d_lo), abs(d_hi))
        tgt = Fraction(*a3[f"{tag}_target_ub"])
        assert ub < tgt, f"Arm 3-{tag} ub {ub} >= {tgt}"
        print(f"[GREEN] Arm 3-{tag} (n=23, m=10, M=2, +Ch+R1=0): 23*{tag} <= {float(ub):.10f} < {tgt}")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r25_pouly_r3_r5_hierarchy.json")
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            jpath = a
            break
    data = json.load(open(jpath))

    if "--red1" in sys.argv:
        data["arm1_n23_m11_unb_R3_dual"]["y"][0][0] -= data["arm1_n23_m11_unb_R3_dual"]["y"][0][1]
        try:
            verify(data)
        except AssertionError as e:
            print(f"[RED1 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red2" in sys.argv:
        b0 = data["arm2_n25_m12_unb_R3_primal"]["basic_entries"][0]
        b0[1] = str(int(b0[1]) + int(b0[2]))
        try:
            verify(data)
        except AssertionError as e:
            print(f"[RED2 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red3" in sys.argv:
        data["arm3_n23_m10_M2_sim_R3_R5_duals"]["R5_target_ub"] = [-7, 1]
        try:
            verify(data)
        except AssertionError as e:
            print(f"[RED3 EXPECTED FAIL] {e}")
            return 1
        return 0

    verify(data)
    print("[ALL 3 ARMS OF ZERO-FLOAT POULY R(3)/R(5) HIERARCHY PASSED!]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
