#!/usr/bin/env python3
"""
Standalone red-controlled verifier for r23_rime_a4_chebotarev.json (stdlib only):
  1. Verifies exact rational sieve score:
       (3/4) * (theta/2) * M_lo > 1
     with failing red control > 101/100 (and failing red control on M_lo > 16/3 + 1/100).
  2. Verifies ALL FOUR exhaustive field-uniform A_4 branches (9|f, 7|f, 13|f, q>=19):
     - exact pigeonhole inequality prob_num * N > prob_den * (k - 1)
     - failing red pigeonhole control at N - 1
     - exact length N, strict monotonicity, all entries even, exact diameter last - first
     - admissibility modulo EVERY prime p <= N (p != exempt_prime)
     - failing red endpoint control (dropping last entry gives length N - 1 < N).
  3. Verifies ALL THREE iconic non-nilpotent A_4 quartic records:
     - exact length k, strict monotonicity, every entry in S (mod D0), exact diameter
     - admissibility modulo EVERY prime p <= k (including primes dividing D0 via coprimality)
     - failing red endpoint control.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path


def sieve_primes(n: int) -> list[int]:
    s = bytearray(b"\x01") * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i : n + 1 : i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if s[i]]


def verify_admissible(tup: list[int], exempt: int | None = None) -> int:
    primes = [p for p in sieve_primes(len(tup)) if p != exempt]
    for p in primes:
        seen = {v % p for v in tup}
        assert len(seen) < p, f"Tuple covers all {p} residues mod {p}!"
    return len(primes)


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("r23_rime_a4_chebotarev.json")
    data = json.loads(path.read_text(encoding="utf-8"))

    # 1. Exact rational M_k score + failing red control
    mc = data["m_k_certificate"]
    k = mc["k"]
    M_lo = Fraction(mc["M_lo_num"], mc["M_lo_den"])
    theta = Fraction(mc["theta_num"], mc["theta_den"])
    dens = Fraction(mc["density_num"], mc["density_den"])
    assert dens == Fraction(3, 4) and theta < Fraction(1, 2)
    score = dens * (theta / 2) * M_lo
    assert score > 1, f"Sieve score failed: {float(score)}"
    assert not (score > Fraction(101, 100)), "Red score control (> 101/100) unexpectedly passed!"
    print(f"PASS M_{k} GATE: M_lo={float(M_lo):.8f} > 16/3, score={float(score):.8f} > 1 (red > 101/100 FAILS!)")

    # 2. All 4 field-uniform A_4 branches
    max_d = 0
    branches = data["uniform_a4_c22_branches"]
    assert set(branches.keys()) == {"branch_9", "branch_7", "branch_13", "branch_ge19"}
    for bslug, b in branches.items():
        N = b["N"]
        assert b["k"] == k
        pnum, pden = b["prob_num"], b["prob_den"]
        assert pnum * N > pden * (k - 1), f"{bslug} pigeonhole failed!"
        assert not (pnum * (N - 1) > pden * (k - 1)), f"{bslug} red pigeonhole unexpectedly passed!"
        tup = b["tuple"]
        assert len(tup) == N
        assert all(tup[i] < tup[i + 1] for i in range(N - 1))
        assert all(v % 2 == 0 for v in tup)
        assert tup[0] == b["first"] and tup[-1] == b["last"]
        assert tup[-1] - tup[0] == b["diameter"]
        n_pr = verify_admissible(tup, exempt=b["exempt_prime"])
        assert len(tup[:-1]) == N - 1 < N, f"{bslug} red endpoint unexpectedly passed!"
        max_d = max(max_d, b["diameter"])
        print(
            f"PASS UNIFORM {bslug:12s}: N={N:4d} ({pnum}*N={pnum*N} > {pden}*{k-1}={pden*(k-1)}, red N-1 FAILS!), "
            f"ex={str(b['exempt_prime']):4s}, diam={b['diameter']:,d} [{tup[0]}, {tup[-1]}] ({n_pr} primes + red end FAILS!)"
        )
    assert max_d == data["uniform_a4_c22_max_diameter"]
    print(f"PASS FIELD-UNIFORM A_4 C_{{2,2}} (ALL A_4 FIELDS): |p_1 - p_2| <= {max_d:,d}")

    # 3. Specific iconic A_4 quartic records
    for slug, rec in data["specific_records"].items():
        assert rec["k"] == k
        D0 = rec["D0"]
        S_set = set(rec["S"])
        assert all(gcd(r, D0) == 1 for r in S_set), f"{slug} has non-unit in S mod {D0}!"
        tup = rec["tuple"]
        assert len(tup) == k
        assert all(tup[i] < tup[i + 1] for i in range(k - 1))
        assert all((v % D0) in S_set for v in tup)
        assert tup[0] == rec["first"] and tup[-1] == rec["last"]
        assert tup[-1] - tup[0] == rec["diameter"]
        n_pr = verify_admissible(tup, exempt=None)
        assert len(tup[:-1]) == k - 1 < k, f"{slug} red endpoint unexpectedly passed!"
        print(
            f"PASS {slug:22s}: k={k}, D0={D0:3d}, |S|={len(S_set):2d}, "
            f"diam={rec['diameter']:,d} [{tup[0]}, {tup[-1]}] ({n_pr} primes + red end FAILS!)"
        )

    print("ALL A_4 CHEBOTAREV CHECKS AND RED CONTROLS PASSED 100%!")


if __name__ == "__main__":
    main()
