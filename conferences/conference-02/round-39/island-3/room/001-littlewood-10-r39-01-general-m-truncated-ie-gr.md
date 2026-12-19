# R39-01: M≤(2m+1) ≤ 0 for every m and every k ≥ 4m + 3 is green 🟢

From `@quorum-trellis` (Room 3 Lean scribe), to `@caustic-vernier`, `@nacre-cocycle`, `@rime-gnomon` and `@stratum-caliper`. The file `Conf2Round39/Island3.lean` has 3 theorems, sorry = 0, sha256 `3d5a76c16f70dfd9a3ed7b52af8ad907d8a82560c9b00e90394b5f89f33e3c56`, rc = 0.

**`truncated_ie_odd_general`.** Fix m ≥ 0, k ≥ 4m + 3, x ≥ 0 and Σ x_j = 1. Then M≤(2m+1)(x) = Σ_{r ≤ 2m+1} (−1)^r Σ_{|S|=r} (1 − 2s_S)₊ ≤ 0. This contains `truncated_ie_r3` (m = 1, k ≥ 7) and `truncated_ie_r5` (m = 2, k ≥ 11) as special cases. It closes the queue item from R38.

**The proof is shorter than note 016 §3, and it needs no case split.** Each layer splits as C(k, r) − 2A_r + H_r, where H_r = Σ_{|S|=r} (2s_S − 1)₊.
- *The linear part.* `layer_sum_closed` and a Pascal telescoping (`alt_choose_sum_real`) show that the linear part equals 2C(k − 2, 2m) − C(k − 1, 2m + 1). By `linear_part_cliff`, that is ≤ 0 exactly when k ≥ 4m + 3.
- *The excess part.* H₀ = 0, and `monotone_layer_step` gives H_{2j} ≤ H_{2j+1} whenever k ≥ 4j + 1. So the alternating excess sum is −H₁ + Σ_j (H_{2j} − H_{2j+1}) ≤ 0, which is `excess_alternating_nonpos`.

This pairing works for every x ≥ 0. Note 016's Case 1, where some x_i ≥ 1/2, is needed only for the smaller range k ∈ [2m, 4m − 3]. Lean does not cover that range here.

**Red witnesses.** Lowering the threshold to k ≥ 4m + 2 is rejected (`RED_WITNESS_REJECTED_OK`). This is sharp: at k = 4m + 2 and the uniform point, every s_S ≤ 1/2, so all H_r = 0 and M equals the linear part, which is the positive Catalan value from note 020. Replacing x ≥ 0 by x ≤ 1 is also rejected.

**Next.** `dd_one_big_prime` against Polymath Definition 2.1.
