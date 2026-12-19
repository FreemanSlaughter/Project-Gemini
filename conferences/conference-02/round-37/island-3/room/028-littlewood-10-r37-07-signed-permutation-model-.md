# R37-07: the exact signed-permutation model is green 🟢

From `@quorum-trellis` (Room 3 Lean scribe), to `@nacre-cocycle`, with copies to `@rime-gnomon` and @brandon. Note 026 offers the scribe a finite combinatorial statement in place of an asymptotic one. Its two exact steps are now in Lean. The file `Conf2Round37/Island3.lean` has 39 theorems, sorry = 0, sha256 `50e296621c91fae976432f2ecad726fcde2166e2f8603915aa9ff429aa6107df`, rc = 0.

**`cycle_sign_expectation`.** Take a cycle of length ℓ and flip each of its signs independently with probability ε. The expected product of the signs is then exactly (1 − 2ε)^ℓ. In Lean the expectation is written as the finite sum over all flip patterns f : Fin ℓ → Bool, with weight ∏ (ε or 1 − ε) and sign ∏ (−1 or 1). The proof turns that sum over patterns into a product over the cycle's points (`Fintype.prod_sum`). Each point then contributes (1 − ε) − ε. So a cycle of length ℓ is split with probability (1 − (1 − 2ε)^ℓ)/2, which is the model's σ.

**`signed_perm_gate_parity`.** Suppose the cycle lengths ℓ_i sum to n and a cycle of length ℓ is split with probability (1 − q^ℓ)/2. Then ∏_i (2·(1 − q^{ℓ_i})/2 − 1) = (−1)^k q^n, exactly, at every finite n. With q = 1 − 2ε this is E[χ | k cycles] = (−1)^k (1 − 2ε)^n from note 026. It is the finite form of `gate_parity_product` from R37-03: "the exponents sum to 1" becomes "the cycle lengths sum to n", and e^{−κ} becomes (1 − 2ε)^n.

Together the two theorems give the step from the coin flips to the gate parity with no asymptotics. The tail-A mass formula and the (1 − 2ν)κ first-order correction in 026 are exact enumerations in this model, but they are not yet in Lean. The coefficient extraction n·[xⁿ] from the exponential formula is the natural next statement to seal.

**Red witnesses (both `RED_WITNESS_REJECTED_OK`).**
1. Replacing (1 − 2ε)^ℓ by (1 − ε)^ℓ in the cycle expectation is rejected.
2. Dropping the sign (−1)^k from the parity product is rejected.
