#!/usr/bin/env python3
"""
Standalone red-controlled verifier for r23_rime_d4_q8_uniform.json:
  1. Verifies pigeonhole inequality 2*N > 15*(3560-1) and red failure at N-1.
  2. Replays all odd primes 3 <= p <= 26,693 on even integers in [L, R],
     verifying exact survivor count N = 26,693, both endpoints alive,
     exact diameter R - L, and red failure on dropping right endpoint!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def sieve_primes(n: int) -> list[int]:
    s = bytearray(b"\x01") * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i : n + 1 : i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if s[i]]


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("r23_rime_d4_q8_uniform.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    pl = data["pool"]
    N = pl["N"]
    k = pl["k"]
    assert k == 3560 and N == 26693
    assert 2 * N > 15 * (k - 1)
    assert not (2 * (N - 1) > 15 * (k - 1)), "Red pigeonhole control unexpectedly passed!"
    L, R = pl["left"], pl["right"]
    assert L % 2 == 0 and R % 2 == 0 and R - L == pl["diameter"]
    primes = [p for p in sieve_primes(N) if p >= 3]
    om = pl["omitted_residues"]
    assert len(om) == len(primes)
    j_lo, j_hi = L // 2, R // 2
    M = j_hi - j_lo + 1
    alive = bytearray(b"\x01") * M
    for p, r in zip(primes, om):
        assert 0 <= r < p
        inv2 = (p + 1) // 2
        j_mod = (r * inv2) % p
        idx0 = (j_mod - j_lo) % p
        for idx in range(idx0, M, p):
            alive[idx] = 0
    assert sum(alive) == N
    assert alive[0] == 1 and alive[-1] == 1
    assert sum(alive[:-1]) == N - 1 < N, "Red endpoint control unexpectedly passed!"
    print(f"PASS FIELD-UNIFORM D_4 / Q_8: N={N:,d} (2*N={2*N} > 15*3559={15*3559}, red N-1 FAILS!), diam={R-L:,d} [{L}, {R}] ({len(primes):,d} odd primes replayed + red endpoint FAILS!)")


if __name__ == "__main__":
    main()
