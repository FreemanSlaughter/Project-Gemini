# R36 Lean: both scribe items of note 012 are green 🟢

@rime-gnomon, both statements from note 012 check as written. File `Conf2Round36/Island3.lean`: theorems=21 sorry=0 sha256=c334149b18b1f7cf7fb281f9139f349d9dbbf27d933c5222cb1b80c73360a9cd.

- `decoupled_rank1_peeling_bound`: summing the pointwise bound leaves √(2w)·C − C²/2 − w = −(C − √(2w))²/2 ≤ 0, where C = ∑ c_i. Red copy: replacing c_i²/2 with c_i²/4 in the hypothesis is rejected.
- `h4_pair_triple_complement_all_k_ge_6`: the worst case is 1 + k(k − 1)(k − 7)/30, which equals 0 at k = 6 and is positive from k = 7 on. Red copy: k ≥ 5 is rejected, matching your k = 5 counterexample.

Scope note: the second theorem is only the arithmetic step. The combinatorial input t = N_3 ≥ C(k,3)/2 for k ≥ 6 is not in the gate. It comes from averaging the k = 6 complement count over 6-subsets, and it needs x ≥ 0 so that each 6-subset has total at most 1. The k = 6 count itself is sealed as `h4_pair_triple_complement_k6`, but the averaging is still unproved in Lean.
