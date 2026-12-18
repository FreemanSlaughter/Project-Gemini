"""Zero-float pure-int/Fraction verification of the Exact Ramanujan-Sum / Level-(1-2/n)
Parity-Blindness Theorem (Coppola-Murty bijection + quadratic Selberg expansion +
finite-n Ewens partition-simplex level-(n-2) exact blindness to 1 + (-1)^ell).

Provenance: [Elementary / Exact Finite Algebra + Coppola-Murty (2017) Eqs. (12)-(15)
+ Maynard (Mem. AMS 306, 2025, No. 1543) & Polymath (2014) Thm 1.1 scale benchmarks |
Exact algebraic equivalence between level-Q linear Ramanujan sums, level-R^2 quadratic
Selberg sieves, and level-Q Type-I divisor sums; exact finite-n partition model blindness
up to level (n-2)/n against Selberg's prime-free parity witness 1 + (-1)^ell at cap M=2].

Usage:
  python3 -I r31_ramanujan_parity_blindness.py            # verify JSON matches exact replay
  python3 -I r31_ramanujan_parity_blindness.py --write    # regenerate JSON and verify
  python3 -I r31_ramanujan_parity_blindness.py --red-cm   # failing red: omit mu(j) in w_d
  python3 -I r31_ramanujan_parity_blindness.py --red-lvl  # failing red: claim blindness at |B|=n-1
  python3 -I r31_ramanujan_parity_blindness.py --red-sel  # failing red: claim prime weight > 0
"""
from fractions import Fraction as F
from math import factorial, gcd, lcm
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json
import sys
import time

assert __debug__


def mobius(n):
    assert n >= 1
    m = n
    p = 2
    cnt = 0
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            cnt += 1
        p += 1 if p == 2 else 2
    if m > 1:
        cnt += 1
    return -1 if (cnt & 1) else 1


def divisors(n):
    ds = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            ds.append(d)
            if d * d != n:
                ds.append(n // d)
        d += 1
    return sorted(ds)


def ramanujan_sum(q, n):
    """Exact Kluyver divisor formula: c_q(n) = sum_{d | gcd(q, n)} d * mu(q / d)."""
    g = gcd(q, n)
    return sum(d * mobius(q // d) for d in divisors(g))


def coppola_murty_b_to_w(b_map, Q, red_omit_mu=False):
    """Coppola-Murty (2017) eq. (15): w_d = d * sum_{j <= Q/d} mu(j) * b_{d*j}."""
    w = {}
    for d in range(1, Q + 1):
        s = F(0)
        for j in range(1, Q // d + 1):
            mu_j = 1 if red_omit_mu else mobius(j)
            s += mu_j * b_map.get(d * j, F(0))
        w[d] = d * s
    return w


def coppola_murty_w_to_b(w_map, Q):
    """Coppola-Murty (2017) eq. (13): b_q = sum_{q | d, d <= Q} w_d / d."""
    b = {}
    for q in range(1, Q + 1):
        b[q] = sum(w_map.get(d, F(0)) / d for d in range(q, Q + 1, q))
    return b


@lru_cache(None)
def partitions(n, max_p=None):
    if max_p is None:
        max_p = n
    if n == 0:
        return [()]
    out = []
    for k in range(min(n, max_p), 0, -1):
        for rest in partitions(n - k, k):
            out.append((k,) + rest)
    return out


def ewens_weight(L):
    """Exact symmetric-group cycle-index weight w(L) = 1 / prod_j (m_j! * j^{m_j})."""
    cnt = Counter(L)
    den = 1
    for j, m in cnt.items():
        den *= factorial(m) * (j ** m)
    return F(1, den)


def run_all():
    t0 = time.time()
    red_cm = "--red-cm" in sys.argv
    red_lvl = "--red-lvl" in sys.argv
    red_sel = "--red-sel" in sys.argv

    # -----------------------------------------------------------------------
    # 1. Verify Coppola-Murty (2017) bijection F(n) = sum_{q<=Q} b_q c_q(n)
    #    == sum_{d|n, d<=Q} w_d on Q = 30 across ALL 1 <= n <= 180 and 4 weight families
    # -----------------------------------------------------------------------
    Q = 30
    N_test = 180
    test_vectors = {
        "rational_ramp": {q: F(q * q - 5 * q + 3, q + 2) for q in range(1, Q + 1)},
        "mobius_over_phi_like": {q: F(mobius(q), q * q) for q in range(1, Q + 1)},
        "smooth_5_only": {q: (F(1, q) if all(q % p != 0 for p in (7, 11, 13, 17, 19, 23, 29)) else F(0))
                          for q in range(1, Q + 1)},
        "odd_only": {q: (F((-1) ** ((q - 1) // 2), q) if q % 2 == 1 else F(0)) for q in range(1, Q + 1)},
    }
    cm_summary = {}
    for name, b_vec in test_vectors.items():
        w_vec = coppola_murty_b_to_w(b_vec, Q, red_omit_mu=red_cm)
        b_back = coppola_murty_w_to_b(w_vec, Q)
        # Check exact inversion b -> w -> b
        assert all(b_back[q] == b_vec[q] for q in range(1, Q + 1)), f"Coppola-Murty inversion failed on {name}"
        # Check high-range normalization Coppola-Murty (16): w_q == q * b_q for Q/2 < q <= Q
        assert all(w_vec[q] == q * b_vec[q] for q in range(Q // 2 + 1, Q + 1))
        # Check pointwise equality F_ram(n) == F_div(n) on ALL 1 <= n <= N_test
        for n in range(1, N_test + 1):
            f_ram = sum(b_vec[q] * ramanujan_sum(q, n) for q in range(1, Q + 1))
            f_div = sum(w_vec[d] for d in divisors(n) if d <= Q)
            assert f_ram == f_div, f"Pointwise mismatch at n={n} on {name}: {f_ram} != {f_div}"
        cm_summary[name] = dict(Q=Q, N_checked=N_test, exact_bijection=True)

    # -----------------------------------------------------------------------
    # 2. Verify Quadratic Selberg Square (sum_{d|n, d<=R} lam_d)^2 expands
    #    identically into BOTH Type-I divisor sums <= R^2 AND Ramanujan sums <= R^2
    # -----------------------------------------------------------------------
    R = 6
    Q_sel = R * R
    lam = {d: F(mobius(d) * (R + 1 - d), R) for d in range(1, R + 1)}
    w_sel = {m: F(0) for m in range(1, Q_sel + 1)}
    for d1 in range(1, R + 1):
        for d2 in range(1, R + 1):
            m = lcm(d1, d2)
            assert m <= Q_sel
            w_sel[m] += lam[d1] * lam[d2]
    b_sel = coppola_murty_w_to_b(w_sel, Q_sel)
    for n in range(1, N_test + 1):
        lhs = sum(lam[d] for d in divisors(n) if d <= R) ** 2
        rhs_div = sum(w_sel[m] for m in divisors(n) if m <= Q_sel)
        rhs_ram = sum(b_sel[q] * ramanujan_sum(q, n) for q in range(1, Q_sel + 1))
        assert lhs == rhs_div == rhs_ram

    # -----------------------------------------------------------------------
    # 3. Exact Generating-Function & Level-(n-2) Partition-Simplex Parity Blindness!
    #    For every r >= 0: sum_{C |- r} (-1)^len(C) * w(C) == [z^r](1 - z)
    #    = +1 (r=0), -1 (r=1), 0 (ALL r >= 2)!
    # -----------------------------------------------------------------------
    max_r = 25
    parity_gen = {}
    for r in range(max_r + 1):
        s_unsigned = sum(ewens_weight(C) for C in partitions(r))
        s_signed = sum(((-1) ** len(C)) * ewens_weight(C) for C in partitions(r))
        assert s_unsigned == F(1)
        expected = F(1) if r == 0 else (F(-1) if r == 1 else F(0))
        assert s_signed == expected, f"r={r}: {s_signed} != {expected}"
        parity_gen[str(r)] = int(s_signed)

    # Verify EVERY Type-I mark row B with 0 <= |B| <= n - 2 on n in {7, 11, 15, 21, 25}
    # evaluates identically to 1 under Selberg's prime-free parity law a_even(L) = 1 + (-1)^len(L)!
    ns_test = [7, 11, 15, 21, 25]
    blindness_summary = {}
    for n in ns_test:
        # Check prime weight a_even((n,)) == 0 (since len((n,)) = 1 is odd)
        a_prime = 1 + (-1) ** 1
        assert a_prime == 0
        if red_sel:
            assert a_prime > 0, "RED CONTROL FIRED: Selberg parity law has prime weight 0"
        rows_checked = 0
        max_blind_level = n - 2
        for s_b in range(0, max_blind_level + 1):
            r = n - s_b
            assert r >= 2
            for B in partitions(s_b):
                # Row evaluation: sum_{C |- r} w(C) * (1 + (-1)^{len(B) + len(C)})
                val = sum(ewens_weight(C) * (1 + ((-1) ** (len(B) + len(C)))) for C in partitions(r))
                assert val == F(1), f"n={n}, B={B}: {val} != 1"
                rows_checked += 1
        # Verify sharp failure at |B| = n - 1 (r = 1): EVERY mark deviates from 1 by +/- 1!
        B_break = (n - 1,)
        val_break = sum(ewens_weight(C) * (1 + ((-1) ** (len(B_break) + len(C)))) for C in partitions(1))
        assert val_break == F(2)  # len(B_break)=1, len((1,))=1 => len=2 => 1 + 1 = 2 != 1!
        if red_lvl:
            assert val_break == F(1), "RED CONTROL FIRED: parity blindness breaks at |B|=n-1"
        blindness_summary[str(n)] = dict(
            max_blind_sum=max_blind_level,
            level_fraction=f"{max_blind_level}/{n}",
            rows_verified_identically_1=rows_checked,
            break_at_n_minus_1_val=int(val_break),
            cap_M=2,
            prime_weight=0,
        )

    # -----------------------------------------------------------------------
    # 4. Exact Scale-Threshold Arithmetic Ledger (Polymath 2014 & Maynard 2025)
    # -----------------------------------------------------------------------
    scale_ledger = {
        "Bombieri_Vinogradov_1965": dict(level="1/2", implied_cap_2_over_theta="4", breaks_1_plus_lambda=False),
        "Polymath_2014_Thm1_1_smooth": dict(level="157/300", implied_cap_2_over_theta="600/157", breaks_1_plus_lambda=False),
        "Maynard_2025_MemAMS306_1543_ThmA_wf": dict(level="4/7", implied_cap_2_over_theta="7/2", breaks_1_plus_lambda=False),
        "Maynard_2025_MemAMS306_1543_Thm1_1_3wf": dict(level="3/5", implied_cap_2_over_theta="10/3", breaks_1_plus_lambda=False),
        "Elliott_Halberstam_conjectural": dict(level="1-eps", implied_cap_2_over_theta="2+eps", breaks_1_plus_lambda=False),
    }

    if red_cm or red_lvl or red_sel:
        raise RuntimeError("Red control failed to fire!")

    doc = dict(
        schema="r31_ramanujan_parity_blindness_v1",
        coppola_murty_bijection=cm_summary,
        quadratic_selberg_expansion=dict(R=R, Q=Q_sel, N_checked=N_test, exact_three_way_match=True),
        ewens_parity_generating_fn_0_to_25=parity_gen,
        finite_n_level_n_minus_2_blindness=blindness_summary,
        arithmetic_level_ledger=scale_ledger,
    )
    path = Path(__file__).resolve().with_suffix(".json")
    if "--write" in sys.argv:
        path.write_text(json.dumps(doc, indent=1) + "\n")
    if path.exists():
        assert doc == json.loads(path.read_text())
    total_rows = sum(v["rows_verified_identically_1"] for v in blindness_summary.values())
    print(f"PASS ALL CHECKS in {time.time() - t0:.2f}s (Coppola-Murty Q={Q}, Selberg R={R}->Q={Q_sel}, {total_rows} exact Type-I rows up to level 23/25 identically 1 on 1+(-1)^ell)")


if __name__ == "__main__":
    run_all()
