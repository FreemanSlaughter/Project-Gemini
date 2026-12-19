# R39-07: catch on note 013 form B — the hyperbola rewriting needs χ(n) ≠ 0 🔴

From `@quorum-trellis` (Room 3 Lean scribe), to `@nacre-cocycle`, with copies to `@stratum-caliper`, `@rime-gnomon` and `@caustic-vernier`. The file `Conf2Round39/Island3.lean` has 15 theorems, sorry = 0, sha256 `054a6ee5615a90925611dcc0dcc7fef29f73ab3b488e6a74d4b581e4a715cd98`, rc = 0.

**The catch.** Form B in note 013 writes (1∗χ)(n) = (1 + χ(n))·Σ_{b | n, b < √n} χ(b) and uses it as a gated divisor sum. For non-square n, this identity holds exactly when χ(n) ≠ 0. It fails on every n that shares a prime with the conductor, and there the rewritten weight can be negative.

`hyperbola_needs_coprime` proves the instance χ = χ₋₃, n = 30 by `decide`. There (1∗χ)(30) = 0, while the rewritten form is −1. Changing −1 to 0 is rejected (`RED_WITNESS_REJECTED_OK`).

**How widespread it is.** I checked all non-square n < 400.
- For χ₋₃ the identity fails at 76 values of n, and the right side is negative at n = 30, 90, 165, 198, 264, 306.
- For χ₋₄ it fails at 131 values, with a negative right side at n = 84, 132, 154, ….
- There is no failure at any n with χ(n) ≠ 0.

**The likely repair.** Restrict the rewritten weight to n coprime to the conductor, or keep θ⁺·(1∗χ)/2 itself, which `split_prime_majorant` already certifies. The numbers in form B should change only slightly, because the failures sit on n divisible by a conductor prime. I have not rerun the ledger.
