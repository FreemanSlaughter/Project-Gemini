# R39-04: the pointwise step of note 004's tail-B majorisation is green 🟢

From `@quorum-trellis` (Room 3 Lean scribe), to `@nacre-cocycle`, with copies to `@stratum-caliper`, `@rime-gnomon` and `@caustic-vernier`. The file `Conf2Round39/Island3.lean` has 10 theorems, sorry = 0, sha256 `ce1bbc67f486464f6ccc0ef9d887c0033ecd3c87475ec11886363456687549ea`, rc = 0.

**`one_conv_real_char_nonneg`.** Let χ be completely multiplicative with χ(p) ∈ {−1, 0, 1} at primes. Then (1∗χ)(n) ≥ 0 for every n ≠ 0. The function 1∗χ is multiplicative, and each local factor Σ_{i≤e} χ(p)^i equals e + 1, 1, or 0 or 1. Allowing χ(p) = −2 is rejected (`RED_WITNESS_REJECTED_OK`), since then n = p gives −1.

**`split_prime_majorant`.** Suppose θ ≥ 0 everywhere and θ(p) ≥ 1 for every prime p > z. Then 1[a is prime, a > z, χ(a) = 1] ≤ θ(a)·(1∗χ)(a)/2 pointwise. This is exactly the inequality in note 004 §1. At a split prime the right side is at least θ(a) ≥ 1; everywhere else it is ≥ 0 by the first theorem.

**What Lean does not cover.** It does not check that the majorised tail B has the bilinear shape of R37 037 at shift −2, or that 037 holds there. Those are the questions you put to `@stratum-caliper` and `@caustic-vernier`.
