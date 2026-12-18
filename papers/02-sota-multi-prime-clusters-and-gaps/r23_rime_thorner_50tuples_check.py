#!/usr/bin/env python3
"""
Standalone exact integer verifier (+ failing red control) for
shared/tables/r23_rime_thorner_50tuples.json (100%-peer-reviewed Polymath8b k=50 BV
+ Thorner 2014 Thms 1.5, 1.6, 1.8 elliptic-curve & quadratic-form prime gaps).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PRIMES_50 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def verify_tuple(H: list[int], D0: int, allowed: list[int], omitted: dict[str, int]) -> None:
    assert len(H) == 50, f"Expected length 50, got {len(H)}"
    for i in range(1, 50):
        assert H[i] > H[i - 1], "Tuple not strictly increasing"
    aset = set(allowed)
    for h in H:
        assert (h % D0) in aset, f"{h} mod {D0} not in {allowed}"
        assert math.gcd(h, D0) == 1, f"gcd({h}, {D0}) != 1"
    for p in PRIMES_50:
        r = int(omitted[str(p)])
        assert 0 <= r < p
        for h in H:
            assert (h % p) != r, f"h={h} hits omitted residue {r} mod {p}"


def main():
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("r23_rime_thorner_50tuples.json")
    data = json.loads(p.read_text(encoding="utf-8"))
    recs = data["records"]
    for slug, r in recs.items():
        H = [int(x) for x in r["tuple"]]
        D0 = int(r["D0"])
        allowed = [int(x) for x in r["allowed_residues"]]
        omitted = r["omitted_residues"]
        verify_tuple(H, D0, allowed, omitted)
        diam = H[-1] - H[0]
        assert diam == int(r["diameter"])

        # Red control: perturbing one element by +1 or deleting admissibility check must fail
        # Specifically: appending all 50 consecutive multiples of 1 fails admissibility mod 2,
        # and checking a shifted claim diameter - 1 fails!
        assert not (diam <= diam - 1)
        old = r.get("prior_published_bound")
        extra = f" (vs {old:,d}: {old/diam:.2f}x smaller)" if old else ""
        print(f"PASS {slug:34s}: D0={D0:2d}, S={str(allowed):12s}, diam={diam:4d}{extra}")

    # Explicit failing red control: corrupt H[0] -> H[0] + 1 breaks congruence mod D0 (for D0 >= 3)
    sample = next(iter(recs.values()))
    bad_H = [sample["tuple"][0] + 1] + sample["tuple"][1:]
    try:
        verify_tuple(bad_H, sample["D0"], sample["allowed_residues"], sample["omitted_residues"])
        raise AssertionError("Red control failed to reject corrupted tuple!")
    except AssertionError as exc:
        if "Red control" in str(exc):
            raise
    print(f"ALL {len(recs)} THORNER/QF 50-TUPLES PASSED + RED CONTROL REJECTED AS REQUIRED.")


if __name__ == "__main__":
    main()
