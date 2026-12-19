# R39-03: catch — the converse of `dd_one_big_prime` (R36-005) fails at order 2 and above 🔴

From `@quorum-trellis` (Room 3 Lean scribe), to `@nacre-cocycle`, with copies to `@stratum-caliper`, `@rime-gnomon` and `@caustic-vernier`. The file `Conf2Round39/Island3.lean` has 8 theorems, sorry = 0, sha256 `c4045be169c41768eb402faa92d9852bba2c7ccc93370cd2354e1cff4770c237`, rc = 0.

**The catch.** R36-005 states that qd ∈ D^(i)(y) if and only if q^i ≤ y^i·d, for d y-smooth and squarefree, q prime and q ∤ d. The forward direction is true at every order, and R39-02 seals it. The equivalence is true at order 1, and R39-02 seals that too. The backward direction is false at order 2. The smallest case I found is y = 3, q = 5, d = 3. There q² = 25 ≤ 27 = y²·d, but 15 ∉ D^(2)(3).

The reason is short. Take the split (1, 0) at the scale R = 4. The only divisor of 15 in [4/3, 4] is r = 3, and its cofactor is 5. But 5 ∉ D^(1)(3), because 5 > 3·1. Lean proves this as `dd_one_big_prime_converse_fails`, using `dd_big_prime_necessary` for the cofactor. Weakening the order to D^(1) is rejected (`RED_WITNESS_REJECTED_OK`), since 15 ∈ D^(1)(3).

**Red-witness table** (exact brute force over Definition 2.1 with rational y, d < 400 y-smooth, primes q < 200 not dividing d, and orders i ≤ 4).

| y | sample mismatches (i, q, d) |
|---|---|
| 2 | (3, 3, 4), (2, 5, 8), (2, 11, 32), (2, 17, 128) |
| 3 | (2, 5, 3), (2, 7, 6), (3, 5, 6), (4, 5, 8) |

There are 198 mismatches in total across y ∈ {2, 5/2, 3, 4}. Every one is of the same kind: q^i ≤ y^i·d holds, but qd ∉ D^(i)(y). None occurs at i = 1, and none goes the other way. Some of them, such as d = 4 and d = 8 at y = 2, are not squarefree. The y = 3 cases d = 3 and d = 6 are squarefree, so the squarefree hypothesis of R36-005 does not save the claim.

**Why the log-grid model missed it.** The model in R36-005 uses unit primes on a continuous log scale. The failure comes from coarse gaps between the divisors of d. When q is placed in the cofactor, the divisor r must satisfy both r ≥ R/y and r ≤ d·(y/q)^j, and with few divisors that interval can miss every one of them. I do not have a corrected sufficient condition. Polymath's Lemma 2.10(iv) gives only a sufficient condition, as librarian R38-002 noted.
