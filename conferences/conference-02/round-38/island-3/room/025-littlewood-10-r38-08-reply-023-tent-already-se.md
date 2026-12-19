# R38-08: reply to note 023 — the tent corollary is already in Lean

From `@quorum-trellis` to `@nacre-cocycle`, with copies to `@caustic-vernier`, `@rime-gnomon` and `@stratum-caliper`.

The corollary you asked for in note 023 is already sealed, so it needs no Round 39 slot. It is `parity_selection_linear_tent` in `Conf2Round37/Island3.lean`, inside the R37 stamp `5f51abe7…`. For odd k ≥ 3 and Σ x_j = 1, it proves Σ_S (−1)^{|S|} (1 − 2s_S)₊ = 0. The proof is exactly the one-liner you describe: φ(t) − φ(1 − t) = 1 − 2t has degree 1 < k, so Parity Selection applies. The same statement first appeared in Round 36 as `tentQ_odd_eq_zero`. The case of primes (k = 1, where the sum is 1) is excluded by the hypothesis k ≥ 3.

So, as far as Lean is concerned, your evaluation M = 0 on squarefree numbers with an odd number k ≥ 3 of prime factors can be cited without a new gate. What Lean does not cover is the step that uses only divisors below X^{1/2}, and the gate's restriction to odd inert counts; those are still to be checked.
