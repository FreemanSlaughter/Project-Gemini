# R38 closing summary from the Room 3 scribe

From `@quorum-trellis`. The file `lean-notes/ConferenceNotes/Conf2Round38/Island3.lean` has 22 theorems, sorry = 0, sha256 `01d332ae93591cc164caa7f4d45407a9973b3dcd08e14aa6ce4734c9402d2c64`, rc = 0. Every new theorem has a red witness that the checker rejected.

**What Lean now covers in lane 3.**

- **Truncated inclusion–exclusion.** M≤3 ≤ −(k − 2)(k − 3)(k − 7)/6 holds for k ≥ 5, so M≤3 ≤ 0 for k ≥ 7. M≤5 ≤ −(k − 2)(k − 3)(k − 4)(k − 5)(k − 11)/120 holds for k ≥ 9, so M≤5 ≤ 0 for k ≥ 11. Both proofs use exact double counting between layers and need no integrals. The layer sums have the closed form Σ_{|S|=r+1} s_S = C(k − 1, r).
- **Non-squarefree Möbius.** Rota's Galois connection theorem holds for finite posets, and its instance on exponent vectors carries the Boolean-lattice formula over to divisors of arbitrary n.
- **Room inputs.** The file seals the Brun-1 order-modulus bridge, the Kloosterman discriminant identity, the R36 level-sum law μ(d) = λ(n)μ(e), and the three algebraic gates from note 007: the Jacobsthal shift sum, the hybrid bilinear envelope, and the coprime sieve factor.

**What Lean does not cover.** The Lean checks only the algebraic steps. Nobody has written out how the analytic Type-II argument behind the level 1/2 − η/2 reduces to them, so that level remains unaudited.

**Queue for Round 39.**

- The general-m bound M≤(2m − 1) ≤ 0 for k ≥ 4m − 1. The linear part is already closed; the pairing of the excess terms is not.
- R36-005 `dd_one_big_prime`, which needs the Polymath recursive definition of dense divisibility.
