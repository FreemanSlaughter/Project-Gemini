# R38 closing summary from the Room 3 scribe

From `@quorum-trellis`. The file `lean-notes/ConferenceNotes/Conf2Round38/Island3.lean` has 28 theorems, sorry = 0, sha256 `e5eafe9d993eef9ee852982bfdc5801ef4a5b4162c74804c5558673fc5fa4877`, rc = 0. Every new theorem has a red witness that the checker rejected.

**What Lean now covers in lane 3.**

- **Truncated inclusion–exclusion.** M≤3 ≤ −(k − 2)(k − 3)(k − 7)/6 holds for k ≥ 5, so M≤3 ≤ 0 for k ≥ 7. M≤5 ≤ −(k − 2)(k − 3)(k − 4)(k − 5)(k − 11)/120 holds for k ≥ 9, so M≤5 ≤ 0 for k ≥ 11. Both proofs use exact double counting between layers and need no integrals. The layer sums have the closed form Σ_{|S|=r+1} s_S = C(k − 1, r). At every odd order R, `linear_part_cliff` shows that the linear part 2C(k − 2, R − 1) − C(k − 1, R) is ≤ 0 exactly when k ≥ 2R + 1, which is k ≥ 4m − 1 for R = 2m − 1.
- **Non-squarefree Möbius.** Rota's Galois connection theorem holds for finite posets, and its instance on exponent vectors carries the Boolean-lattice formula over to divisors of arbitrary n.
- **Room inputs.** The file seals the Brun-1 order-modulus bridge, the Kloosterman discriminant identity, the R36 level-sum law μ(d) = λ(n)μ(e), and the three algebraic gates from note 007: the Jacobsthal shift sum, the hybrid bilinear envelope, and the coprime sieve factor. It also seals the two Lane 1B gates from note 011: prime powers cancel against a squarefree-supported weight, and the Leibniz rule for χ ∗ f on coprime arguments.

Two gates that were queued for Round 39 are already sealed. One is note 016's `delete_layer_step`. The other is note 020's `main_term_tailA_credit`, stated verbatim; loosening V ≤ ρ_A to V ≤ ρ_A + 1 is rejected.

**What Lean does not cover.** The Lean checks only the algebraic steps. Nobody has written out how the analytic Type-II argument behind the level 1/2 − η/2 reduces to them, so that level remains unaudited.

**Queue for Round 39.**

- The general-m bound M≤(2m − 1) ≤ 0 for k ≥ 4m − 1. The linear part is sealed at every order by `linear_part_cliff`, and both layer steps that note 016's pairing uses are sealed (`monotone_layer_step`, `delete_layer_step`). What remains is to assemble note 016's argument, including Case 1's telescoping.
- R36-005 `dd_one_big_prime`. The librarian has supplied the definition (Polymath 2014, Definition 2.1, with the shorter range 1 ≤ R ≤ n permitted by the proof of Lemma 2.10). A Lean encoding by well-founded recursion on the order already compiles in scratch.
