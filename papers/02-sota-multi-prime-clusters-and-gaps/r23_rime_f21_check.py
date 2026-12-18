#!/usr/bin/env python3
"""
Standalone stdlib-only red-controlled verifier for r23_rime_f21_chebotarev.json
(smallest odd-order non-abelian group F_21 = C_7 rtimes C_3, order 21):
  1. Verifies exact rational sieve score:
       (3/7) * (theta/2) * M_lo > 1
     with failing red control > 1005/1000.
  2. Verifies ALL FOUR exhaustive field-uniform F_21 branches (9|f, 7|f, 13|f, q0>=19):
     - exact pigeonhole inequality prob_num * N > prob_den * (k - 1)
     - failing red pigeonhole control at N - 1
     - replays EVERY odd prime 3 <= p <= N (p != exempt) on even integers in [L, R]
     - exact survivor count N, both endpoints alive, exact diameter, red endpoint failure.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def sieve_primes(n: int) -> list[int]:
    s = bytearray(b"\x01") * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i : n + 1 : i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if s[i]]


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("r23_rime_f21_chebotarev.json")
    data = json.loads(path.read_text(encoding="utf-8"))

    mc = data["m_k_certificate"]
    k = mc["k"]
    M_lo = Fraction(mc["M_lo_num"], mc["M_lo_den"])
    theta = Fraction(mc["theta_num"], mc["theta_den"])
    dens = Fraction(mc["density_num"], mc["density_den"])
    assert dens == Fraction(3, 7) and theta < Fraction(1, 2)
    score = dens * (theta / 2) * M_lo
    assert score > 1, f"F_21 score failed: {float(score)}"
    assert not (score > Fraction(1005, 1000)), "Red score control (> 1005/1000) unexpectedly passed!"
    print(f"PASS M_{k} GATE: M_lo={float(M_lo):.8f} > 28/3, score={float(score):.10f} > 1 (red > 1005/1000 FAILS!)")

    branches = data["uniform_f21_branches"]
    assert set(branches.keys()) == {"branch_9", "branch_7", "branch_13", "branch_ge19"}
    max_d = 0
    for bslug, b in branches.items():
        N = b["N"]
        assert b["k"] == k
        pnum, pden = b["prob_num"], b["prob_den"]
        assert pnum * N > pden * (k - 1)
        assert not (pnum * (N - 1) > pden * (k - 1)), f"{bslug} red pigeonhole unexpectedly passed!"
        Lb, Rb = b["left"], b["right"]
        assert Lb % 2 == 0 and Rb % 2 == 0 and Rb - Lb == b["diameter"]
        ex = b["exempt_prime"]
        pb = [p for p in sieve_primes(N) if p >= 3 and p != ex]
        omb = b["omitted_residues"]
        assert len(omb) == len(pb)
        jl, jh = Lb // 2, Rb // 2
        Mb = jh - jl + 1
        ab = bytearray(b"\x01") * Mb
        for p, r in zip(pb, omb):
            assert 0 <= r < p
            inv2 = (p + 1) // 2
            j_mod = (r * inv2) % p
            idx0 = (j_mod - jl) % p
            for idx in range(idx0, Mb, p):
                ab[idx] = 0
        assert sum(ab) == N
        assert ab[0] == 1 and ab[-1] == 1
        assert sum(ab[:-1]) == N - 1 < N, f"{bslug} red endpoint unexpectedly passed!"
        max_d = max(max_d, b["diameter"])
        print(
            f"PASS UNIFORM {bslug:12s}: N={N:5,d} ({pnum}*N={pnum*N} > {pden}*{k-1}={pden*(k-1)}, red N-1 FAILS!), "
            f"ex={str(ex):4s}, diam={b['diameter']:,d} [{Lb}, {Rb}] ({len(pb):,d} primes + red end FAILS!)"
        )
    assert max_d == data["uniform_f21_max_diameter"]
    print(f"PASS FIELD-UNIFORM F_21 7-CYCLE (ALL F_21 FIELDS): |p_1 - p_2| <= {max_d:,d}")
    print("ALL F_21 CHEBOTAREV CHECKS AND RED CONTROLS PASSED 100%!")


if __name__ == "__main__":
    main()
