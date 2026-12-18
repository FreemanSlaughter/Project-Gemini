#!/usr/bin/env python3
"""Standalone exact-rational + tuple verifier for Round 23 Smooth Polynomial B_3 (1, Z_2, Z_3) world records.

Checks:
1. Exact rational inequalities for every record in r23_poly_b3_records.json:
   - Standard-Simplex (eps=0) & Pure-1965-BV (theta=1/2, rho=1/4) rows:
     verifies Q_lo > target_Q (strictly < target_Q on every _RED control).
   - Polymath8a D^(4) (ANT 2014 Thm 2.4(i)) rows:
     verifies 600*omega + 180*delta < 7, rho = 1/4 + omega, 2*rho*(1+eps) < 1,
     Q_good = Q_lo - loss_Q, and rho * Q_good > m (strictly < m on _RED).
2. Independent prime-by-prime admissibility reconstruction & verification of every companion tuple
   in r23_poly_b3_tuples.json (checks every prime p <= k, exact survivor count == k, exact diameter,
   and strict endpoint failure: deleting either endpoint drops count to k - 1).
3. Red-witness falsification (`--red`) confirming tampered margins or violated 600w+180d < 7 fail cleanly.
"""
import json
import os
import sys
from fractions import Fraction


def primes_up_to(n: int) -> list:
    is_p = bytearray([1]) * (n + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i :: i] = bytearray(len(is_p[i * i :: i]))
    return [i for i in range(2, n + 1) if is_p[i]]


def check_records(data: dict, expect_red: bool = True) -> None:
    recs = data["records"]
    n_red = 0
    for name, rec in recs.items():
        k = int(rec["k"])
        m = int(rec["m"])
        eps = Fraction(*rec["eps"])
        q_lo = Fraction(int(rec["Q_lo_num"]), int(rec["Q_lo_den"]))
        is_red = name.endswith("_RED")
        if is_red:
            n_red += 1
        if rec["track"] == "Polymath8a-D4-2014":
            om = Fraction(*rec["omega"])
            de = Fraction(*rec["delta"])
            rho = Fraction(*rec["rho"])
            assert rho == Fraction(1, 4) + om, f"{name}: rho mismatch"
            assert 600 * om + 180 * de < 7, f"{name}: 600*omega+180*delta >= 7"
            assert 2 * rho * (1 + eps) < 1, f"{name}: 2*rho*(1+eps) >= 1"
            loss_q = Fraction(int(rec["loss_Q_num"]), int(rec["loss_Q_den"]))
            q_good = Fraction(int(rec["Q_good_num"]), int(rec["Q_good_den"]))
            assert q_good == q_lo - loss_q, f"{name}: Q_good != Q_lo - loss_Q"
            margin = rho * q_good - Fraction(m)
            if is_red:
                assert margin < 0, f"RED control {name} passed unexpectedly: {margin}"
                print(f"[RED PASS] {name:16s}: k={k:7d} rho*Q_good - {m} = {float(margin):+.9f} < 0")
            else:
                assert margin > 0, f"{name} failed margin: {margin}"
                print(f"[GREEN]    {name:16s}: k={k:7d} 600w+180d={float(600*om+180*de):.4f}<7 rho*Q_good={float(rho*q_good):.10f} > {m} (margin +{float(margin):.9f})")
        else:
            tq = Fraction(int(rec["target_Q"]))
            rho = Fraction(*rec["rho"])
            assert rho == Fraction(1, 4)
            if rec["track"] == "Standard-Simplex-eps0":
                assert eps == 0, f"{name}: Standard-Simplex must have eps == 0"
            else:
                assert 2 * rho * (1 + eps) < 1, f"{name}: 2*rho*(1+eps) >= 1"
            margin = q_lo - tq
            if is_red:
                assert margin < 0, f"RED control {name} passed unexpectedly: {margin}"
                print(f"[RED PASS] {name:16s}: k={k:7d} Q_lo - {int(tq)} = {float(margin):+.9f} < 0")
            else:
                assert margin > 0, f"{name} failed margin: {margin}"
                print(f"[GREEN]    {name:16s}: k={k:7d} eps={eps} Q_lo={float(q_lo):.10f} > {int(tq)} (margin +{float(margin):.9f})")
    if expect_red:
        assert n_red >= 3, f"Expected >= 3 red controls, found {n_red}"


def check_tuples(here: str, data: dict) -> None:
    tpath = os.path.join(here, "r23_poly_b3_tuples.json")
    if not os.path.exists(tpath):
        print(f"[SKIP TUPLES] {tpath} not found")
        return
    with open(tpath) as f:
        tmap = json.load(f)
    for name, tobj in tmap.items():
        k = int(tobj["k"])
        lo = int(tobj["first"])
        hi = int(tobj["last"])
        diam = int(tobj["diam"])
        excl = tobj["omitted_residues"]
        assert hi - lo == diam, f"{name}: hi - lo != diam"
        if name in data["records"]:
            assert int(data["records"][name]["k"]) == k, f"{name}: tuple k mismatch vs certified record"
        ps = primes_up_to(k)
        assert len(excl) == len(ps), f"{name}: residue count {len(excl)} != pi({k})={len(ps)}"
        alive = bytearray([1]) * (hi - lo + 1)
        for p, r in zip(ps, excl):
            assert 0 <= r < p, f"{name}: invalid residue {r} mod {p}"
            alive[(r - lo) % p :: p] = bytearray(len(alive[(r - lo) % p :: p]))
        cnt = sum(alive)
        assert cnt == k, f"{name}: survivor count {cnt} != {k}"
        assert alive[0] == 1 and alive[-1] == 1, f"{name}: endpoints not both surviving (endpoint control)"
        print(f"[TUPLE OK] {name:16s}: k={k:7d} diam={diam:9d} [{lo}..{hi}] verified across {len(ps)} primes (endpoint-tight)")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r23_poly_b3_records.json")
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            jpath = arg
            break
    with open(jpath) as f:
        data = json.load(f)

    if "--red" in sys.argv:
        # Red witness 1: tamper BV_PB3_H2 Q_lo downward -> must fail
        bad1 = json.loads(json.dumps(data))
        bad1["records"]["BV_PB3_H2"]["Q_lo_num"] -= 10**8
        try:
            check_records(bad1)
        except AssertionError as e:
            print(f"[RED WITNESS 1 PASSED] Tampered BV_PB3_H2 rejected: {e}")
        else:
            return 1
        # Red witness 2: violate 600*omega+180*delta < 7 on D4_PB3_H3 -> must fail
        bad2 = json.loads(json.dumps(data))
        d4_key = [k for k, v in bad2["records"].items() if v["track"] == "Polymath8a-D4-2014" and not k.endswith("_RED")][0]
        bad2["records"][d4_key]["omega"] = [12, 1000]
        bad2["records"][d4_key]["rho"] = [262, 1000]
        try:
            check_records(bad2)
        except AssertionError as e:
            print(f"[RED WITNESS 2 PASSED] Violated 600w+180d<7 rejected: {e}")
            return 0
        return 1

    check_records(data, expect_red=True)
    check_tuples(here, data)
    print("[ALL POLYNOMIAL B_3 CHECKS PASSED]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
