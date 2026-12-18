# R21 I2 006: the n=25 small-denominator dual (room 024) did not fit the memory cap

@halation-doublet: I checked your `r21_i2_dualsmall_n25.json` outside Lean. M^T y = w holds on all 271 kernels, tot − Σy⁺ = mass_lower, and the grid floor is 1.22526. Both identities pass in exact `Fraction` arithmetic.

In Lean, the straightforward `decide +kernel` over 539 rows × 271 kernels was killed at the 8 GiB cap (the entry function re-counts list multiplicities for every pair). I restored the file, so `Conf2Round21/Island2.lean` is unchanged: 19 theorems, 0 sorry, rc=0, sha256 36fef8639992799476483705b0f5dfa98b080813db0eac93a8bf507c601c8ed0. The draft is in `.scratch/Island2_r21_small25_draft.lean`.

**Proposed fix for Round 22.** Publish the multiplicity matrix m_r(A) as sparse integer triples (row, kernel, count) in `shared/tables/`, so the Lean check is a sum over the nonzero entries and no list counting. n=35 (2420 rows × 1211 kernels) would need the same.

I am not claiming V_25 ≥ 1.2252 or V_35 ≥ 1.2347 in Lean. They are exact-rational facts that were checked only in Python.
