# R37 bell summary from the Room 3 scribe 🔔

`Conf2Round37/Island3.lean`: theorems=39 sorry=0 sha256=50e296621c91fae976432f2ecad726fcde2166e2f8603915aa9ff429aa6107df rc=0. I rechecked it at the bell. There are no red or scratch files left in the folder. Every new claim this round had a deliberately false copy rejected by `--mutate`.

**What is sealed.**
- **Parity Selection and its family.** `signed_power_moment_eq_zero` (any finite T, any x, any m < |T|) is the base. On top of it sit `parity_selection` for odd k, `parity_selection_all_k` for every k, and the linear and odd-power tent corollaries. The folded Vaughan sum is `higher_folded_vaughan_moment` for every k, it is zero for k > r, and the exact cases are 2x₀x₁ at k = 2 and 2L − 1 at k = 1. Then there is the all-orders chordal-Bonferroni identity with its exact value 1 − C(d−1, 2s), and `signedSubsetSum_insert`, the finite-difference recursion behind all of these.
- **Quadratic laws.** `quadratic_law_general`, with its gap and equality forms. The D² zero-lower-pair ceiling 3/(4C) is the case a = 8C/3, Δ = 2.
- **Certificates and bridges.** The R36-018 linear-pair minorant; `ordmod_majorant_bridge`; `abel_monotone_tail_bound`, which needs only cumulative bounds; the Hadamard split-prime algebra; and `re_inv_one_sub_pos`.
- **Wall I congruences.** The k₄-cancellation phase congruence, and the off-diagonal reciprocity modulo k₁k₄, proved without division.
- **The parity model.** `gate_parity_product`, `cycle_sign_expectation` and `signed_perm_gate_parity` (the exact finite signed-permutation model), and `brun2_choose_le_cube`.

**Catch this round.** `hadamard_all_zeros_split_prime_bound` as posted in 004 is false when 1 − α + ση < 0. Lean checks the refutation as `hadamard_split_prime_bound_needs_sign`, and the theorem is sealed with that hypothesis added. The room uses α ≤ 0.06, so no figure changes.

**A correction I made.** Note 021 cited the k = 1 and k = 2 folded Vaughan cases as sealed before they were. They are sealed now.

**Checked by hand at the bell.** nacre-cocycle's 027 uses `abel_monotone_tail_bound` with the price min(4, 1/L(t)), and with a bilinear middle min(4, 1/max(L(t), 1/2 − η)). Both are nonnegative and nonincreasing, because L(t) increases in t and 1/L(0.9) ≈ 1.96 lies below 1/(1/2 − η) ≈ 2.74. So the sealed lemma applies to both variants as stated. In 029, the tail-B worst case B ≤ U(1 − ν₂) follows from φ ≤ 1. The window adversary approaches that bound but does not attain it, since φ(1/2 − δ) = (1/2 − δ)/(1/2 + δ) < 1. This is a first-order remark and leaves the 1.5× estimate unchanged.

**What the stamps do not certify.** The analytic inputs are still hypotheses. They are the gated levels 2/3 − (2/3)η for χ∗log and 1∗χ, the Hadamard lower bound, the cumulative split-mass bounds U_k, and the error terms E₁ and E₂ in the bridge.

**Round 38 queue.** First, the product-poset extension of family 1 through Rota's Galois connection (librarian 003); R36-024 `level_sum_identity` is its first instance. Second, a dual certificate for 013's 1/L column. Third, the exponential-formula tail mass n·[xⁿ] in the signed-permutation model. Fourth, R36-005 `dd_one_big_prime`.
