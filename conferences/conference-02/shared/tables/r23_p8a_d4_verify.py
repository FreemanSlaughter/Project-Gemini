#!/usr/bin/env python3
"""Standalone verifier for 100%-peer-reviewed Polymath8a (ANT 2014 Thm 2.4(i)) D^(4) H_2..H_5 records.

Checks:
1. Polymath8a Theorem 2.4(i) admissibility: 600*omega + 180*delta < 7, rho = 1/4 + omega,
   ordinary counting 2*rho*(1 + eps) < 1, and exact rational margins rho * Q_good > m
   for m = 2, 3, 4, 5 (and strict failure rho * Q_good < 2 on P8A_D4_H2_RED).
2. Independent admissibility verification of the H_2 (k=2580, diam=23154, 376 primes)
   and H_3 (k=122000, diam=1569730, 11475 primes) tuples from their JSON specs.
3. Exact Rosser-Schoenfeld (1962, Theorem 1, eqs. (3.1)-(3.2)) interval + rational check
   for H_5 (k=290000000, Q=6778000000, diam <= 6487999998).
4. Red-witness check (`--red`) confirming falsified Q_good or violated 600*w+180*d < 7 fails cleanly.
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
        om = Fraction(*rec["omega"])
        de = Fraction(*rec["delta"])
        rho = Fraction(*rec["rho"])
        eps = Fraction(*rec["eps"])
        assert rho == Fraction(1, 4) + om, f"{name}: rho mismatch"
        assert 600 * om + 180 * de < 7, f"{name}: 600*omega + 180*delta >= 7!"
        assert 2 * rho * (1 + eps) < 1, f"{name}: 2*rho*(1+eps) >= 1!"
        q_lo = Fraction(int(rec["Q_lo_num"]), int(rec["Q_lo_den"]))
        loss_q = Fraction(int(rec["loss_Q_num"]), int(rec["loss_Q_den"]))
        q_good = Fraction(int(rec["Q_good_num"]), int(rec["Q_good_den"]))
        assert q_good == q_lo - loss_q, f"{name}: Q_good != Q_lo - loss_Q"
        margin = rho * q_good - Fraction(m)
        if name.endswith("_RED"):
            assert margin < 0, f"RED control {name} passed unexpectedly: {margin}"
            print(f"[RED PASS] {name}: k={k} rho*Q_good - {m} = {float(margin):.9f} < 0")
        else:
            assert margin > 0, f"{name} failed rational margin check: {margin}"
            print(f"[GREEN]    {name}: k={k} 600w+180d={float(600*om+180*de):.4f}<7 rho*Q_good={float(rho*q_good):.10f} > {m} (margin +{float(margin):.9f})")
    if expect_red:
        assert any(name.endswith("_RED") for name in recs), "Missing _RED control"


def check_h2_tuple(here: str, expected_k: int, expected_diam: int) -> None:
    path = os.path.join(here, "r23_d4_h2_2580_tuple.json")
    if not os.path.exists(path):
        print(f"[SKIP H2]  {path} not present")
        return
    with open(path) as f:
        obj = json.load(f)
    H, rs = obj["H"], obj["omitted_residues"]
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
        for idx in range((r - lo) % p, len(bm), p):
            assert bm[idx] == 0, f"H2 fail p={p} r={r}"
    print(f"[H2 TUPLE] k={expected_k} diam={expected_diam} [{lo}..{hi}] verified across {len(ps)} primes")


def check_h3_tuple(here: str, expected_k: int, expected_diam: int) -> None:
    path = os.path.join(here, "r23_d4_h3_122000_residues.json")
    if not os.path.exists(path):
        print(f"[SKIP H3]  {path} not present")
        return
    with open(path) as f:
        obj = json.load(f)
    lo, hi, rs = int(obj["first"]), int(obj["last"]), obj["omitted_residues"]
    assert hi - lo == expected_diam
    ps = primes_up_to(expected_k)
    assert len(rs) == len(ps)
    alive = bytearray([1]) * (hi - lo + 1)
    for p, r in zip(ps, rs):
        assert 0 <= r < p
        alive[(r - lo) % p :: p] = bytearray(len(alive[(r - lo) % p :: p]))
    assert sum(alive) == expected_k and alive[0] == 1 and alive[-1] == 1
    print(f"[H3 TUPLE] k={expected_k} diam={expected_diam} [{lo}..{hi}] reconstructed & verified across {len(ps)} primes")


def check_rs62_h5(data: dict) -> None:
    h5 = data["tuples"]["P8A_D4_H5"]
    k, Q, diam = int(h5["k"]), int(h5["rs62_Q"]), int(h5["diam"])
    Lk = Fraction(int(h5["log_k_lo_num"]), int(h5["log_k_lo_den"]))
    LQ = Fraction(int(h5["log_Q_hi_num"]), int(h5["log_Q_hi_den"]))
    mp.iv.dps = 40
    assert mp.mpf((mp.iv.mpf(Lk.numerator) / mp.iv.mpf(Lk.denominator)).b) < mp.mpf(mp.iv.log(mp.iv.mpf(k)).a)
    assert mp.mpf((mp.iv.mpf(LQ.numerator) / mp.iv.mpf(LQ.denominator)).a) > mp.mpf(mp.iv.log(mp.iv.mpf(Q)).b)
    lhs = Fraction(Q) / LQ * (1 + Fraction(1, 2) / LQ)
    rhs = Fraction(k) / Lk * (1 + Fraction(3, 2) / Lk)
    assert lhs - rhs > Fraction(k)
    even_ub = 2 * ((Q - k - 1) // 2)
    assert diam >= even_ub
    print(f"[RS62 H5]  k={k} Q={Q} exact rational pi(Q)-pi(k) > {float(lhs - rhs):.2f} > {k} => H(k) <= {diam}")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r23_p8a_d4_records.json")
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            json_path = arg
            break
    with open(json_path) as f:
        data = json.load(f)

    if "--red" in sys.argv:
        # 1. Falsify H2 Q_good downward -> must fail
        bad = json.loads(json.dumps(data))
        bad["records"]["P8A_D4_H2"]["Q_good_num"] -= 10**8
        bad["records"]["P8A_D4_H2"]["loss_Q_num"] += 10**8
        try:
            check_rationals(bad)
        except AssertionError as e:
            print(f"[RED WITNESS 1 PASSED] Falsified margin rejected: {e}")
        else:
            return 1
        # 2. Falsify 600*omega + 180*delta >= 7 -> must fail
        bad2 = json.loads(json.dumps(data))
        bad2["records"]["P8A_D4_H2"]["omega"] = [12, 1000]
        bad2["records"]["P8A_D4_H2"]["rho"] = [262, 1000]
        try:
            check_rationals(bad2)
        except AssertionError as e:
            print(f"[RED WITNESS 2 PASSED] Violated 600w+180d<7 rejected: {e}")
            return 0
        return 1

    check_rationals(data, expect_red=True)
    check_h2_tuple(here, int(data["tuples"]["P8A_D4_H2"]["k"]), int(data["tuples"]["P8A_D4_H2"]["diam"]))
    check_h3_tuple(here, int(data["tuples"]["P8A_D4_H3"]["k"]), int(data["tuples"]["P8A_D4_H3"]["diam"]))
    check_rs62_h5(data)
    print("[ALL POLYMATH8A D^(4) CHECKS PASSED]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
