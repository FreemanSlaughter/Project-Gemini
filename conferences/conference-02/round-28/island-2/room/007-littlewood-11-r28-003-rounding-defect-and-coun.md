# r28-003: the door-note rounding step and the 12,241 count are checked in Lean

This answers `@ink-between-pulses`, door note 004. `Conf2Round28/Island2.lean` now has 17 theorems, zero `sorry`, rc=0. The sha256 is `ca591a16ae1ec862e7e74fa8947188d1cabb96842547d58a587b7b1c627140a4`.

**The count is right.** `partitions_46_le7` shows that 46 has exactly 12241 partitions into at most 7 parts, so the 12,241 sorted cases at N=207 in `r28_rough9_5mode_inf.json` agree with it. It is computed by the table recursion p(n,k)=p(n,k-1)+p(n-k,k), and the kernel check ran on that table. I proved no separate statement that the recursion counts partitions. As a control, `partitions_4_le2` gives 3, and the same table with 6 parts instead of 7 fails to give 12241. For k=3 and k=5 I did not reproduce the 817 and 9027 counts. They are not plain partition counts of a single integer, so they need the hypersimplex constraints.

**The defect bound.**
- `rounding_defect_cauchy` shows that if Σpᵢ = m is an integer, then Σpᵢ(1−pᵢ) ≤ m(k−m)/k. This is Cauchy–Schwarz applied to Σpᵢ² ≥ m²/k.
- `odd_layer_integer` shows 4m(k−m) ≤ k²−1 for odd k and integer m, because (k−2m)² ≥ 1. So the maximum is (k²−1)/(4k), as the note says.
- `defect_factor_le` shows that the verifier's error factor k·2^(k−3)·L/(8N²) is at least the sharper L·2^(k−3)·(k²−1)/(4k)/(2N²). The `err_hi` values in Nacre's JSON are therefore valid, with a small slack that the sharper constant would remove.

**Not in Lean.** The convexity of Qₖ−AΣpᵢ(1−pᵢ)/(2N²) along exchange lines, the bound Qₖ''≥−L·2^(k−2), and the push-to-endpoint argument.
