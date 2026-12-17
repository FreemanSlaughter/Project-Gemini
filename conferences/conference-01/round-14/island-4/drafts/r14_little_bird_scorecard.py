#!/usr/bin/env python3
"""Definitive --red-verified "Little Bird vs Reality" Commercial-Practicality Scorecard
for Round 14, Island 4 (Taskforce C: @sheaf-transom & @coset-gimbal).

Evaluates exact bit-operations, bare & Tate-series RAM bytes, 3nm ASIC watt-years,
300 K Landauer thermodynamic watt-years, and exact Pollard-rho crossover bit lengths
across n = 64, 128, 256, 512, 2048, 16384 for 6 apples-to-apples regimes:
  R1. Base Preprint (Dec 16, 2026, honest with hidden L'_0 = O(a B^2) period)
  R2. Papers 01-08 Landed (Tier 3 m-ball, fixed a = ceil(sqrt(n)), honest with L'_0)
  R3. Round 14 Taskforce C Low-RAM (A1-A2 + B1-B3 + optimal (a, d), M_batch = 1)
  R4. Round 14 Taskforce C Hoisted (A1-A3 + B1-B3 + optimal (a, d), M_batch = J_*)
  R5. Proved Architectural Floor (granting star decoupling + zero short-box, keeping
      Y^6 n^{d/2}, 16^a unphased floor, M_{1,s} 2^{a-10} branch floor, K*n RAM floor)
  R6. 4-Miracle Steelman Dream (granting star decoupling, algebraic 4^a oracle,
      zero short-box/branches/slopes, zero B-query/L'_0 loops, keeping Y^6 n^{d/2})

Concrete engineering bars at n = 256 (P-256 / secp256k1, Pollard rho = 2^128):
  - Desktop PC today:         2^55 ops/yr,   64 GB (2^36 B) RAM,  100 W
  - Commercial cluster:       2^80 ops,      1 TB  (2^40 B) RAM,  1 MW (practical: 2^64)
  - Pollard-rho parity:       2^128 ops,     < 1 MB RAM
  - 3nm ASIC energy:          1 pJ/op = 1e-12 J/op -> 3.15576e19 ops/(W*yr) = 2^64.77 ops/(W*yr)
  - 300 K Landauer limit:     k_B T ln 2 = 2.87e-21 J/op -> 1.10e28 ops/(W*yr) = 2^93.15 ops/(W*yr)
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys
from dataclasses import dataclass

SEC_PER_YEAR = 365.25 * 86400.0
ASIC_J_PER_OP = 1.0e-12  # 1 pJ/op (modern 3nm ASIC)
LANDAUER_J_PER_OP = 1.380649e-23 * 300.0 * math.log(2.0)  # 2.8708e-21 J/op at 300 K

LOG2_OPS_PER_WYR_ASIC = math.log2(SEC_PER_YEAR / ASIC_J_PER_OP)          # ~64.77
LOG2_OPS_PER_WYR_LANDAUER = math.log2(SEC_PER_YEAR / LANDAUER_J_PER_OP)  # ~93.15

LOG2_DESKTOP_OPS = 55.0
LOG2_DESKTOP_RAM = 36.0   # 64 GB
LOG2_CLUSTER_OPS = 80.0
LOG2_CLUSTER_OPS_PRAC = 64.0
LOG2_CLUSTER_RAM = 40.0   # 1 TB


@dataclass(frozen=True)
class RegimeSpec:
    code: str
    name: str
    alpha_y: float         # exponent of Y in local/outer main term
    beta_d: float          # exponent of n^d in window/scale term
    app_base: float        # 2304, 16, or 4 (Appendix A base per var)
    s_a_mult: float        # multiple of a in Appendix A rank s
    s_d_mult: float        # multiple of d in Appendix A rank s
    m_box_mult: float      # 2.0 (base), 1.0 (Paper 08 1d-box), 0.0 (Tier 3 / dream)
    b_query_exp: int       # power of B in outer queries + inner L'_0 period (5 base, 4 low-RAM, 2 hoisted, 0 dream)
    a_query_exp: int       # power of a in outer queries + L'_0 (3 base, 2 R14, 0 dream)
    hoist_ram_exp: int     # extra power of B in RAM from sphere DFT hoisting (2 hoisted, 0 otherwise)
    branch_shift: int      # subtracted from a+d for rational-section + negation cuts (0 base, 3 Weierstrass+neg, 10 M_{1,s})
    has_branches: bool     # False in 4-Miracle Dream
    slope_mode: str        # "base" (2g+4)^d, "collapsed" (2r+4)^d, "none" (1)
    deg_pencil: int        # 2 in base, 1 with degree-1 Weierstrass pencil
    base_b_hw: bool        # True with Theorem B3 base-B H_W compression
    optimize_a: bool       # False for fixed a = ceil(sqrt(n)), True for joint (a, d) optimization


REGIMES: list[RegimeSpec] = [
    RegimeSpec(
        code="R1_BASE",
        name="Base Preprint (Dec 16, honest + L'_0)",
        alpha_y=6.0,
        beta_d=0.5,
        app_base=2304.0,
        s_a_mult=11.0,
        s_d_mult=0.0,
        m_box_mult=2.0,
        b_query_exp=5,
        a_query_exp=3,
        hoist_ram_exp=0,
        branch_shift=0,
        has_branches=True,
        slope_mode="base",
        deg_pencil=2,
        base_b_hw=False,
        optimize_a=False,
    ),
    RegimeSpec(
        code="R2_P08_T3",
        name="Papers 01-08 Landed (Tier 3 m-ball, honest + L'_0)",
        alpha_y=12.0,
        beta_d=1.25,
        app_base=16.0,
        s_a_mult=1.0,
        s_d_mult=5.0,
        m_box_mult=0.0,
        b_query_exp=5,
        a_query_exp=3,
        hoist_ram_exp=0,
        branch_shift=0,
        has_branches=True,
        slope_mode="base",
        deg_pencil=2,
        base_b_hw=False,
        optimize_a=False,
    ),
    RegimeSpec(
        code="R3_R14_LOWRAM",
        name="Round 14 Taskforce C (Low-RAM M_batch=1, A1-A2 + B1-B3 + a-opt)",
        alpha_y=12.0,
        beta_d=1.25,
        app_base=16.0,
        s_a_mult=1.0,
        s_d_mult=5.0,
        m_box_mult=0.0,
        b_query_exp=4,
        a_query_exp=2,
        hoist_ram_exp=0,
        branch_shift=3,   # 2 constant Weierstrass sections + global negation
        has_branches=True,
        slope_mode="collapsed",
        deg_pencil=1,
        base_b_hw=True,
        optimize_a=True,
    ),
    RegimeSpec(
        code="R4_R14_HOIST",
        name="Round 14 Taskforce C (Hoisted DFT M_batch=J_*, A1-A3 + B1-B3 + a-opt)",
        alpha_y=12.0,
        beta_d=1.25,
        app_base=16.0,
        s_a_mult=1.0,
        s_d_mult=5.0,
        m_box_mult=0.0,
        b_query_exp=2,
        a_query_exp=2,
        hoist_ram_exp=2,
        branch_shift=3,
        has_branches=True,
        slope_mode="collapsed",
        deg_pencil=1,
        base_b_hw=True,
        optimize_a=True,
    ),
    RegimeSpec(
        code="R5_ARCH_FLOOR_SCEN",
        name="Explicit-Architecture Floor Scenario (explicit branches + dense Tate + 16^a + Y^6 n^{d/2})",
        alpha_y=6.0,
        beta_d=0.5,
        app_base=16.0,
        s_a_mult=1.0,
        s_d_mult=0.0,
        m_box_mult=0.0,
        b_query_exp=2,    # L'_0 = J_* + 1 inner sphere period still present
        a_query_exp=1,
        hoist_ram_exp=0,
        branch_shift=10,  # M_{1,s} rationality ceiling r <= 10 (Belorousski/Bini)
        has_branches=True,
        slope_mode="none",
        deg_pencil=1,
        base_b_hw=True,
        optimize_a=True,
    ),
    RegimeSpec(
        code="R6_4MIRACLE_SCEN",
        name="4-Miracle Steelman Scenario (star->a, 4^a oracle, zero box/B-loops, keeping branches & slopes)",
        alpha_y=6.0,
        beta_d=0.5,
        app_base=4.0,
        s_a_mult=1.0,
        s_d_mult=0.0,
        m_box_mult=0.0,
        b_query_exp=0,
        a_query_exp=0,
        hoist_ram_exp=0,
        branch_shift=3,
        has_branches=True,
        slope_mode="collapsed",
        deg_pencil=1,
        base_b_hw=True,
        optimize_a=True,
    ),
    RegimeSpec(
        code="R7_5MIRACLE_SCEN",
        name="5-Miracle Steelman Scenario (R6 + also zeroing all branches & slopes)",
        alpha_y=6.0,
        beta_d=0.5,
        app_base=4.0,
        s_a_mult=1.0,
        s_d_mult=0.0,
        m_box_mult=0.0,
        b_query_exp=0,
        a_query_exp=0,
        hoist_ram_exp=0,
        branch_shift=0,
        has_branches=False,
        slope_mode="none",
        deg_pencil=1,
        base_b_hw=True,
        optimize_a=True,
    ),
]


def eval_at_ad(
    n: int,
    a: int,
    d: int,
    reg: RegimeSpec,
    *,
    mutant_drop_l0: bool = False,
    mutant_wrong_n0: bool = False,
    mutant_drop_hc: bool = False,
    mutant_free_hoist_ram: bool = False,
    mutant_drop_branches: bool = False,
) -> dict:
    g = math.ceil(a / d)
    log2_n = math.log2(n)
    log2_B = n / a
    log2_Y = g * log2_B

    # Effective alpha_y (Mutant M2: drop N_0 = Y^4 -> Y^2 in shell-free Tier 2/3)
    alpha_y = reg.alpha_y
    if mutant_wrong_n0 and alpha_y >= 12.0:
        alpha_y -= 2.0

    # 1. Outer query + inner L'_0 sphere period
    b_exp = reg.b_query_exp
    if mutant_drop_l0 and b_exp >= 2:
        b_exp -= 2
    log2_queries = reg.a_query_exp * math.log2(max(a, 1)) + b_exp * log2_B
    if reg.code in ("R3_R14_LOWRAM", "R4_R14_HOIST"):
        log2_queries += math.log2(max(log2_B, 1.0))  # O(log B) from Fermat-radix cover

    # 2. Tate parity branches: 2^{a + d - branch_shift} (or 2^{max(0, a - 10)} in explicit-architecture floor)
    if reg.has_branches and not mutant_drop_branches:
        if reg.code == "R5_ARCH_FLOOR_SCEN":
            branch_bits = float(max(0, a - reg.branch_shift))
        else:
            branch_bits = float(max(0, a + d - reg.branch_shift))
    else:
        branch_bits = 0.0

    # 3. Slope partitions: (2 g + 4)^d vs Theorem B1 collapsed (2 r + 4)^d
    s_net = a + 2
    log2_HC = 0.0 if mutant_drop_hc else (math.log2(max(a / 4.0, 1.0)) + log2_B)
    if reg.base_b_hw:
        log2_HW = math.log2(max(a * a / 8.0, 1.0)) + 2.0 * log2_B
    else:
        log2_HW = math.log2(max(a * d / 8.0, 1.0)) + log2_B + log2_Y
    log2_term_W = math.log2(max(d, 1)) + 2.0 * log2_HW
    log2_term_C = math.log2(max(d, 1)) + 2.0 * log2_HC + 2.0 * max(log2_Y - 1.0, 0.0)
    log2_e0 = max(log2_term_W, log2_term_C)
    log2_K_tate = math.log2(30 * reg.deg_pencil) + 2.0 * math.log2(s_net) + log2_e0
    log2_DK = max(log2_K_tate - 2.0 * log2_Y, 2.0 * log2_B)

    if reg.slope_mode == "base":
        slope_bits = d * math.log2(2 * g + 4)
        r_wedges = g
    elif reg.slope_mode == "collapsed":
        m_stride = max(2, int((log2_DK + 2.0) // max(log2_B, 1.0)))
        r_wedges = math.ceil(g / m_stride)
        slope_bits = d * math.log2(2 * r_wedges + 4)
    else:
        r_wedges = 0
        slope_bits = 0.0

    # 4. Main subexponential grid: Y^{alpha_y} * n^{beta_d * d}
    grid_y_bits = alpha_y * log2_Y
    grid_n_bits = reg.beta_d * d * log2_n

    # 5. Lemma 9.2 recursive short-box overhead (K_rec = m * log_2(3) / log_2(5/3) * d)
    if reg.m_box_mult > 0.0:
        # B_0 ~ n -> ell = log(n) / log(5/3)
        k_rec = reg.m_box_mult * (math.log(3.0) / math.log(5.0 / 3.0))
        short_bits = k_rec * d * math.log2(max(n, 2))
    else:
        short_bits = 0.0

    # 6. Appendix A lattice Gaussian sum: app_base^s
    s_app = reg.s_a_mult * a + reg.s_d_mult * d
    app_bits = s_app * math.log2(reg.app_base)

    total_ops_bits = (
        log2_queries
        + branch_bits
        + slope_bits
        + grid_y_bits
        + grid_n_bits
        + short_bits
        + app_bits
    )

    # 7. RAM bounds (bytes):
    #   (a) Bare structural floor: (a + d) series of length 4 Y^2 over F_q (n/8 bytes)
    #   (b) Honest Tate degree K series: (a + d) series of length K_tate over F_q
    #   (c) Sphere-DFT hoisting multiplies live accumulators by J_* ~ (a/4) B^2
    hoist_bits = 0.0
    if reg.hoist_ram_exp > 0 and not mutant_free_hoist_ram:
        hoist_bits = math.log2(max(a / 4.0, 1.0)) + reg.hoist_ram_exp * log2_B

    log2_bare_ram_B = (
        math.log2(max(a + d, 1))
        + 2.0 + 2.0 * log2_Y
        + math.log2(n / 8.0)
        + hoist_bits
    )
    log2_tate_ram_B = (
        math.log2(max(a + d, 1))
        + log2_K_tate
        + math.log2(n / 8.0)
        + hoist_bits
    )

    return {
        "n": n,
        "a": a,
        "d": d,
        "g": g,
        "r_wedges": r_wedges,
        "ops_bits": total_ops_bits,
        "rho_gap_bits": total_ops_bits - (n / 2.0),
        "desktop_gap_bits": total_ops_bits - LOG2_DESKTOP_OPS,
        "cluster_gap_bits": total_ops_bits - LOG2_CLUSTER_OPS,
        "bare_ram_bits": log2_bare_ram_B,
        "tate_ram_bits": log2_tate_ram_B,
        "asic_wyr_bits": total_ops_bits - LOG2_OPS_PER_WYR_ASIC,
        "landauer_wyr_bits": total_ops_bits - LOG2_OPS_PER_WYR_LANDAUER,
        "breakdown": {
            "queries_L0": log2_queries,
            "branches": branch_bits,
            "slopes": slope_bits,
            "grid_y": grid_y_bits,
            "grid_n": grid_n_bits,
            "short_box": short_bits,
            "app_a": app_bits,
        },
    }


def optimize_regime(n: int, reg: RegimeSpec, **kwargs) -> dict:
    a_fixed = math.ceil(math.sqrt(n))
    if reg.optimize_a:
        a_lo = max(2, int(0.25 * math.sqrt(n)))
        a_hi = min(n, max(a_fixed + 8, int(3.0 * math.sqrt(n))))
        # Step coarsely for very large n, finely around optimum
        if a_hi - a_lo <= 160:
            a_vals = list(range(a_lo, a_hi + 1))
        else:
            step = max(1, (a_hi - a_lo) // 80)
            a_vals = list(range(a_lo, a_hi + 1, step))
            if a_fixed not in a_vals:
                a_vals.append(a_fixed)
    else:
        a_vals = [a_fixed]

    best: dict | None = None
    for a in a_vals:
        d_vals = list(range(1, min(a, 180) + 1))
        if a > 180:
            d_vals.extend(range(180, a + 1, max(1, (a - 180) // 40)))
            if a not in d_vals:
                d_vals.append(a)
        for d in d_vals:
            res = eval_at_ad(n, a, d, reg, **kwargs)
            if best is None or res["ops_bits"] < best["ops_bits"]:
                best = res
    assert best is not None
    return best


def find_rho_crossover(reg: RegimeSpec, hi_start: int = 256, hi_cap: int = 524288) -> int:
    """Binary-search exact bit length n (to 32-bit resolution) where ops_bits <= n/2."""
    lo = 64
    hi = hi_start
    while hi < hi_cap and optimize_regime(hi, reg)["rho_gap_bits"] > 0:
        lo = hi
        hi *= 2
    if optimize_regime(hi, reg)["rho_gap_bits"] > 0:
        return -1
    while hi - lo > 32:
        mid = (lo + hi) // 2
        if optimize_regime(mid, reg)["rho_gap_bits"] <= 0:
            hi = mid
        else:
            lo = mid
    return hi


def run_red_mutants() -> None:
    print("\n--- Red-Witness Mutant Controls (6/6 required) ---")
    r1 = REGIMES[0]
    r2 = REGIMES[1]
    r4 = REGIMES[3]
    r5 = REGIMES[4]

    # M1: dropping hidden L'_0 = O(a B^2) inner period understates R1 at n=256 by >= 2 sqrt(n) = 32 bits
    base_256 = optimize_regime(256, r1)
    m1_256 = optimize_regime(256, r1, mutant_drop_l0=True)
    diff_m1 = base_256["ops_bits"] - m1_256["ops_bits"]
    assert diff_m1 >= 31.9, f"M1 failed: diff={diff_m1}"
    print(f"[RED PASS] M1 (dropping hidden L'_0=O(a B^2)): understates R1 n=256 by {diff_m1:.1f} bits")

    # M2: naive N_0 = D_* Y^2 (alpha 12 -> 10) understates Tier 3 at n=2048 by >= 2 log2(Y)
    t3_2048 = optimize_regime(2048, r2)
    m2_2048 = optimize_regime(2048, r2, mutant_wrong_n0=True)
    diff_m2 = t3_2048["ops_bits"] - m2_2048["ops_bits"]
    assert diff_m2 >= 150.0, f"M2 failed: diff={diff_m2}"
    print(f"[RED PASS] M2 (naive N_0=Y^2 in shell-free Tier 3): understates n=2048 by {diff_m2:.1f} bits")

    # M3: illegally dropping H_C = Omega(a B) understates Tate RAM at n=256 (a=16, d=8, g=2) by >= 20 bits
    honest_ram = eval_at_ad(256, 16, 8, r4)
    m3_ram = eval_at_ad(256, 16, 8, r4, mutant_drop_hc=True)
    diff_m3 = honest_ram["tate_ram_bits"] - m3_ram["tate_ram_bits"]
    assert diff_m3 >= 20.0, f"M3 failed: diff={diff_m3}"
    print(f"[RED PASS] M3 (dropping H_C=Omega(a B)): understates Tate RAM by {diff_m3:.1f} bits")

    # M4: hoisting Sphere DFT without paying +log2(J_*) RAM understates hoisted RAM by >= 30 bits at n=256
    h_256 = optimize_regime(256, r4)
    m4_256 = optimize_regime(256, r4, mutant_free_hoist_ram=True)
    diff_m4 = h_256["bare_ram_bits"] - m4_256["bare_ram_bits"]
    assert diff_m4 >= 30.0, f"M4 failed: diff={diff_m4}"
    print(f"[RED PASS] M4 (free Sphere-DFT hoisting RAM): understates hoisted RAM at n=256 by {diff_m4:.1f} bits")

    # M5: dropping M_{1,s} 2^{a-10} branch floor understates R5 Proved Floor at n=256
    f_256 = optimize_regime(256, r5)
    m5_256 = optimize_regime(256, r5, mutant_drop_branches=True)
    diff_m5 = f_256["ops_bits"] - m5_256["ops_bits"]
    assert diff_m5 >= 5.0, f"M5 failed: diff={diff_m5}"
    print(f"[RED PASS] M5 (dropping M_{{1,s}} branch floor): understates R5 n=256 by {diff_m5:.1f} bits")

    # M6: thermodynamic sanity: Landauer ops/W-yr must strictly exceed 3nm ASIC by ~28.4 bits
    thermo_gap = LOG2_OPS_PER_WYR_LANDAUER - LOG2_OPS_PER_WYR_ASIC
    assert 28.0 <= thermo_gap <= 29.0, f"M6 failed: gap={thermo_gap}"
    print(f"[RED PASS] M6 (thermodynamic calibration): Landauer - 3nm ASIC = {thermo_gap:.2f} bits/W-yr")
    print("ALL 6/6 RED-WITNESS MUTANTS PASSED.")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true", help="Run red-witness mutant controls")
    parser.add_argument("--json-out", type=pathlib.Path, default=None, help="Optional JSON output path")
    args = parser.parse_args()

    key_sizes = [64, 128, 256, 512, 2048, 16384]
    report: dict = {"key_sizes": key_sizes, "regimes": {}}

    print("=== LITTLE BIRD VS REALITY: COMMERCIAL-PRACTICALITY SCORECARD ===")
    print(
        f"Benchmarks at n=256 (P-256 / secp256k1): Desktop=2^{LOG2_DESKTOP_OPS:.0f} ops/yr & 64 GiB (2^36 B), "
        f"Cluster=2^{LOG2_CLUSTER_OPS:.0f} ops (practical 2^64) & 1 TiB (2^40 B = 1.0995 TB), Pollard rho=2^128 ops & <1 MiB"
    )
    print(
        f"Energy scenarios (Julian year 31,557,600 s): 3nm ASIC (1 pJ/op) = 2^{LOG2_OPS_PER_WYR_ASIC:.2f} ops/(W*yr), "
        f"Landauer 300 K (assuming 1 bit erased/op) = 2^{LOG2_OPS_PER_WYR_LANDAUER:.2f} erasures/(W*yr)"
    )
    print(
        "Scope note (per @void-lattice-16): R1-R4 are named explicit dense schedules, R5 is an explicit-architecture\n"
        "floor scenario (branch-by-branch + dense Tate array + unphased 16^a), and R6/R7 are 4/5-Miracle Steelman scenarios.\n"
        "None is claimed as a universal Turing/circuit lower bound outside the named schedule model.\n"
    )

    for reg in REGIMES:
        xover = find_rho_crossover(reg)
        rows = [optimize_regime(n, reg) for n in key_sizes]
        report["regimes"][reg.code] = {
            "name": reg.name,
            "rho_crossover_bits": xover,
            "rows": rows,
        }
        print(f"## {reg.code}: {reg.name}")
        print(f"   Pollard-rho crossover: n ~ {xover:,} bits")
        print(
            "   n      | (a,d,g)   | Ops (2^X) | vs Rho   | vs Cluster | Bare RAM  | Tate RAM  | ASIC W-yr | Landauer W-yr"
        )
        print(
            "   -------+-----------+-----------+----------+------------+-----------+-----------+-----------+--------------"
        )
        for r in rows:
            print(
                f"   {r['n']:6d} | ({r['a']:3d},{r['d']:2d},{r['g']:1d}) "
                f"| 2^{r['ops_bits']:7.1f} | {r['rho_gap_bits']:+7.1f}b | {r['cluster_gap_bits']:+9.1f}b "
                f"| 2^{r['bare_ram_bits']:6.1f} B | 2^{r['tate_ram_bits']:6.1f} B "
                f"| 2^{r['asic_wyr_bits']:+6.1f}  | 2^{r['landauer_wyr_bits']:+6.1f}"
            )
        print()

    # Highlight n = 256 side-by-side summary
    print("=== HEAD-TO-HEAD AT n = 256 (P-256 / secp256k1) ===")
    for reg in REGIMES:
        r256 = [r for r in report["regimes"][reg.code]["rows"] if r["n"] == 256][0]
        tib_bare_log2 = r256["bare_ram_bits"] - 40.0
        tib_tate_log2 = r256["tate_ram_bits"] - 40.0
        tb_bare_dec = (r256["bare_ram_bits"] * math.log10(2.0)) - 12.0
        tb_tate_dec = (r256["tate_ram_bits"] * math.log10(2.0)) - 12.0
        bd = r256["breakdown"]
        print(
            f"  {reg.code:18s}: ops=2^{r256['ops_bits']:6.1f} (vs PC +{r256['desktop_gap_bits']:.1f}b, "
            f"vs Clust +{r256['cluster_gap_bits']:.1f}b, vs Rho +{r256['rho_gap_bits']:.1f}b) | "
            f"RAM bare=2^{tib_bare_log2:.1f} TiB (10^{tb_bare_dec:.1f} TB), "
            f"Tate=2^{tib_tate_log2:.1f} TiB (10^{tb_tate_dec:.1f} TB) | "
            f"ASIC=2^{r256['asic_wyr_bits']:+.1f}, Landauer(1b/op)=2^{r256['landauer_wyr_bits']:+.1f} W-yr"
        )
        print(
            f"      breakdown: q+L0={bd['queries_L0']:.1f}, br={bd['branches']:.1f}, "
            f"sl={bd['slopes']:.1f}, Y={bd['grid_y']:.1f}, n^d={bd['grid_n']:.1f}, "
            f"box={bd['short_box']:.1f}, AppA={bd['app_a']:.1f}"
        )

    # Core scorecard assertions
    r4_256 = [r for r in report["regimes"]["R4_R14_HOIST"]["rows"] if r["n"] == 256][0]
    r6_256 = [r for r in report["regimes"]["R6_4MIRACLE_SCEN"]["rows"] if r["n"] == 256][0]
    r7_256 = [r for r in report["regimes"]["R7_5MIRACLE_SCEN"]["rows"] if r["n"] == 256][0]
    assert r4_256["ops_bits"] < 900.0, "R4 at n=256 should be < 2^900"
    assert r6_256["ops_bits"] >= 230.0, "Even 4-Miracle Scenario at n=256 is >= 2^230"
    assert r7_256["ops_bits"] >= 190.0, "Even 5-Miracle Scenario at n=256 is >= 2^190"
    assert r7_256["bare_ram_bits"] >= 43.0, "Even 5-Miracle Scenario bare RAM exceeds 8 TiB at n=256"

    if args.json_out is not None:
        args.json_out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(f"\nWrote JSON scorecard to {args.json_out}")

    if args.red:
        run_red_mutants()
    return 0


if __name__ == "__main__":
    sys.exit(main())
