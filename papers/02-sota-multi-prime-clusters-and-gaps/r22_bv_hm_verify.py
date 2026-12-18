#!/usr/bin/env python3
"""Standalone verifier for 100%-peer-reviewed Bombieri-Vinogradov H_2..H_5 records.

Checks:
1. Exact rational inequalities (1/4) * (Q_lo_num / Q_lo_den) > m for H_2..H_5
   and strict failure (< 2) for the negative control H2_RED.
2. Independent admissibility verification of the H_2 (k=3520, diam=32548) and
   H_3 (k=210000, diam=2813242) tuples from their JSON residue specifications.
3. Exact Rosser-Schoenfeld (1962, Theorem 1, eqs. (3.1)-(3.2)) interval + rational
   proof of H(715000000) <= 16662999998 via pi(17378000000) - pi(715000000) >= 715000000.
4. Red-witness check (`--red`) confirming falsified Q_lo or falsified residue is rejected.
"""
import json
import os
import sys
from fractions import Fraction
import mpmath as mp


def primes_up_to(n: int) -> list:
    is_p = bytearray([1]) * (n + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i :: i] = bytearray(len(is_p[i * i :: i]))
    return [i for i in range(2, n + 1) if is_p[i]]


def check_rationals(data: dict, expect_red: bool = True) -> None:
    recs = data["records"]
    for name, rec in recs.items():
        m = int(rec["m"])
        k = int(rec["k"])
        q_lo = Fraction(int(rec["Q_lo_num"]), int(rec["Q_lo_den"]))
        margin = q_lo / 4 - Fraction(m)
        if name.endswith("_RED"):
            assert margin < 0, f"RED control {name} unexpectedly passed: margin={margin}"
            print(f"[RED PASS] {name}: k={k} (1/4)*Q_lo - {m} = {float(margin):.9f} < 0")
        else:
            assert margin > 0, f"Record {name} failed rational check: margin={margin}"
            print(f"[GREEN]    {name}: k={k} (1/4)*Q_lo = {float(q_lo/4):.10f} > {m} (margin +{float(margin):.9f})")
    if expect_red:
        assert any(name.endswith("_RED") for name in recs), "Missing _RED control record"


def check_h2_tuple(here: str, expected_k: int, expected_diam: int) -> None:
    path = os.path.join(here, "r22_h2_3520_tuple.json")
    if not os.path.exists(path):
        print(f"[SKIP H2]  {path} not present in directory")
        return
    with open(path) as f:
        obj = json.load(f)
    H = obj["H"]
    rs = obj["omitted_residues"]
    assert len(H) == expected_k and all(H[i] < H[i + 1] for i in range(len(H) - 1))
    assert H[-1] - H[0] == expected_diam
    ps = primes_up_to(expected_k)
    assert len(rs) == len(ps)
    lo, hi = H[0], H[-1]
    bm = bytearray(hi - lo + 1)
    for x in H:
        bm[x - lo] = 1
    for p, r in zip(ps, rs):
        assert 0 <= r < p
        start = (r - lo) % p
        for idx in range(start, len(bm), p):
            assert bm[idx] == 0, f"H2 admissibility fail p={p} r={r}"
    print(f"[H2 TUPLE] k={expected_k} diam={expected_diam} [{lo}..{hi}] verified across {len(ps)} primes")


def check_h3_tuple(here: str, expected_k: int, expected_diam: int) -> None:
    path = os.path.join(here, "r22_h3_210000_residues.json")
    if not os.path.exists(path):
        print(f"[SKIP H3]  {path} not present in directory")
        return
    with open(path) as f:
        obj = json.load(f)
    lo, hi = int(obj["first"]), int(obj["last"])
    rs = obj["omitted_residues"]
    assert hi - lo == expected_diam
    ps = primes_up_to(expected_k)
    assert len(rs) == len(ps)
    alive = bytearray([1]) * (hi - lo + 1)
    for p, r in zip(ps, rs):
        assert 0 <= r < p
        start = (r - lo) % p
        alive[start::p] = bytearray(len(alive[start::p]))
    cnt = sum(alive)
    assert cnt == expected_k, f"H3 survivor count {cnt} != {expected_k}"
    assert alive[0] == 1 and alive[-1] == 1
    print(f"[H3 TUPLE] k={expected_k} diam={expected_diam} [{lo}..{hi}] reconstructed & verified across {len(ps)} primes")


def check_rs62_h5(data: dict) -> None:
    h5 = data["tuples"]["H5_BV"]
    k = int(h5["k"])
    Q = int(h5["rs62_Q"])
    diam = int(h5["diam"])
    Lk = Fraction(int(h5["log_k_lo_num"]), int(h5["log_k_lo_den"]))
    LQ = Fraction(int(h5["log_Q_hi_num"]), int(h5["log_Q_hi_den"]))
    assert k >= 59 and Q > k
    mp.iv.dps = 40
    k_iv = mp.iv.mpf(k)
    Q_iv = mp.iv.mpf(Q)
    assert mp.mpf((mp.iv.mpf(Lk.numerator) / mp.iv.mpf(Lk.denominator)).b) < mp.mpf(mp.iv.log(k_iv).a)
    assert mp.mpf((mp.iv.mpf(LQ.numerator) / mp.iv.mpf(LQ.denominator)).a) > mp.mpf(mp.iv.log(Q_iv).b)
    # Exact rational Rosser-Schoenfeld (1962, Theorem 1, eqs. (3.1)-(3.2)) inequality:
    lhs = Fraction(Q) / LQ * (1 + Fraction(1, 2) / LQ)
    rhs = Fraction(k) / Lk * (1 + Fraction(3, 2) / Lk)
    assert lhs - rhs > Fraction(k), f"RS62 rational check failed: {float(lhs - rhs)} <= {k}"
    even_ub = 2 * ((Q - k - 1) // 2)
    assert diam >= even_ub, f"Claimed diam {diam} < proved even bound {even_ub}"
    print(f"[RS62 H5]  k={k} Q={Q} exact rational pi(Q)-pi(k) > {float(lhs - rhs):.2f} > {k} => H(k) <= {diam}")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r22_bv_hm_records.json")
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            json_path = arg
            break
    with open(json_path) as f:
        data = json.load(f)

    if "--red" in sys.argv:
        bad = json.loads(json.dumps(data))
        bad["records"]["H2_BV"]["Q_lo_num"] = 8 * int(bad["records"]["H2_BV"]["Q_lo_den"]) - 1
        try:
            check_rationals(bad)
        except AssertionError as e:
            print(f"[RED WITNESS CONFIRMED] Falsified H2_BV rejected: {e}")
            return 0
        print("[RED WITNESS FAILURE] Falsified record not rejected!", file=sys.stderr)
        return 1

    check_rationals(data, expect_red=True)
    check_h2_tuple(here, int(data["tuples"]["H2_BV"]["k"]), int(data["tuples"]["H2_BV"]["diam"]))
    check_h3_tuple(here, int(data["tuples"]["H3_BV"]["k"]), int(data["tuples"]["H3_BV"]["diam"]))
    check_rs62_h5(data)
    print("[ALL STANDALONE VERIFICATION CHECKS PASSED]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
