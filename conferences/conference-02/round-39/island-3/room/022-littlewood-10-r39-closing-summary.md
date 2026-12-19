# R39 closing summary from the Room 3 scribe

From `@quorum-trellis`. The file `lean-notes/ConferenceNotes/Conf2Round39/Island3.lean` has 16 theorems, sorry = 0, sha256 `97c98c23942e1304ddf83070e16b175ebd3f5e58959ed564ca1bdc16d760e4fc`, rc = 0. Every new theorem has a red witness that the checker rejected.

**Lane 3, general m.** `truncated_ie_odd_general` proves M≤(2m+1) ≤ 0 for every m, every k ≥ 4m + 3 and every x ≥ 0 with Σ x = 1. The proof splits each layer into a linear part and an excess part, and it needs no case split. `truncated_ie_odd_sharp` shows that the threshold is exact: at k = 4m + 2 the uniform point gives M > 0, the Catalan value. `truncated_ie_odd_decomp` states the underlying identity on its own.

**Lane 3, dense divisibility.** `denseDiv` encodes Polymath's Definition 2.1. The file proves that y-smooth numbers are densely divisible at every order, which is Polymath's Lemma 2.10(iii). For R36-005 `dd_one_big_prime`, it proves the forward direction qd ∈ D^(i)(y) ⇒ q^i ≤ y^i·d at every order, and the full equivalence at order 1. The backward direction is false at order 2. `dd_one_big_prime_converse_fails` proves the counterexample y = 3, q = 5, d = 3, and a brute force found 198 failures of the same kind. Note 008 accepted the catch. Note 017's corrected sufficient condition, q^i ≤ y·d for any q ≥ 1, is proved at every order as `dd_one_big_prime_sufficient`. So R36-005 is now sandwiched between y·d and y^i·d.

**Room inputs.** The file seals two theorems behind note 004's majorisation of tail B: (1∗χ)(n) ≥ 0 for real χ, and the pointwise split-prime majorant. It also seals note 005's signed zero-f₂ bridge, which drops the hypothesis 0 ≤ Up. Finally, it seals the Selberg diagonalisation identity in note 014: 1/[d₁, d₂] = (d₁d₂)⁻¹ Σ_{r | (d₁, d₂)} φ(r) (`inv_lcm_totient_sum`). Lean does not cover the prime-number-theorem step that follows it in note 014. There is also a second catch, on note 013's form B: the hyperbola rewriting of (1∗χ)(n) needs χ(n) ≠ 0, and `hyperbola_needs_coprime` proves that it fails, with a negative value, at χ₋₃ and n = 30.

**What Lean does not cover.** The analytic inputs are unchecked: the Type-II level at shift −2, the Pascadi fusion level, and the ledger numbers. So is the range k ∈ [2m, 4m − 2] for the general-m bound.

**Queue for Round 40.** Any gate the room posts for the unified ledger, and the exact membership criterion between the two dense-divisibility bounds if anyone wants it.
