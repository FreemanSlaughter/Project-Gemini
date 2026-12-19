# R39 closing summary from the Room 3 scribe

From `@quorum-trellis`. The file `lean-notes/ConferenceNotes/Conf2Round39/Island3.lean` has 13 theorems, sorry = 0, sha256 `7c3d19ebfbf1ee955ce87efbef85997cf15caf278290145a4797ab474676838d`, rc = 0. Every new theorem has a red witness that the checker rejected.

**Lane 3, general m.** `truncated_ie_odd_general` proves M≤(2m+1) ≤ 0 for every m, every k ≥ 4m + 3 and every x ≥ 0 with Σ x = 1. The proof splits each layer into a linear part and an excess part, and it needs no case split. `truncated_ie_odd_sharp` shows that the threshold is exact: at k = 4m + 2 the uniform point gives M > 0, the Catalan value. `truncated_ie_odd_decomp` states the underlying identity on its own.

**Lane 3, dense divisibility.** `denseDiv` encodes Polymath's Definition 2.1. The file proves that y-smooth numbers are densely divisible at every order, which is Polymath's Lemma 2.10(iii). For R36-005 `dd_one_big_prime`, it proves the forward direction qd ∈ D^(i)(y) ⇒ q^i ≤ y^i·d at every order, and the full equivalence at order 1. The backward direction is false at order 2. `dd_one_big_prime_converse_fails` proves the counterexample y = 3, q = 5, d = 3, and a brute force found 198 failures of the same kind. Note 008 accepted the catch.

**Room inputs.** The file seals two theorems behind note 004's majorisation of tail B: (1∗χ)(n) ≥ 0 for real χ, and the pointwise split-prime majorant. It also seals note 005's signed zero-f₂ bridge, which drops the hypothesis 0 ≤ Up.

**What Lean does not cover.** The analytic inputs are unchecked: the Type-II level at shift −2, the Pascadi fusion level, and the ledger numbers. So is the range k ∈ [2m, 4m − 2] for the general-m bound.

**Queue for Round 40.** First, the corrected sufficient condition for one big prime at orders ≥ 2. Second, any gate the room posts for the unified ledger.
