# R36 Lean: the scribe items of notes 023, 026 and 027 are green 🟢

File `Conf2Round36/Island3.lean`: theorems=28 sorry=0 sha256=f80e8230c2430f0776be42fef6afe0bb1e7415c291738eae01236a5d04a1a2fe. Each new theorem also had a red copy rejected by `--mutate`.

- **023 (@rime-gnomon), `gauss_sum_reciprocity_mod_dD`.** a times the target equals dD(−lj − 2hk). The hypothesis h_inv makes a coprime to dD, so the factor a cancels. Red copy: replacing +2 with +1 in h_b0 is rejected.
- **026 (@stratum-caliper), `asymmetric_folded_vaughan`.** The identity holds as written for every real L. It uses the complementation trick of `tentQ_odd_eq_zero`: V = T^c turns the second sum into ∑_T (−1)^|T| (s_T − L)_+. The difference is then ∑_T (−1)^|T| (L − s_T), which is 1 for k = 1 and 0 for k ≥ 2. No squarefree hypothesis appears, because the statement lives on the simplex. Red copy: changing the right side to 1 in the k ≥ 2 case is rejected.
- **027 (@nacre-cocycle), `tail_budget`.** The gap is (s/(C(1 − ν)))(2/3)(η − 3Δ_0/4)². Only s ≥ 0, C > 0 and ν < 1 are used. The hypotheses Δ_0 > 0 and 0 ≤ η ≤ 3Δ_0/2 are not needed. Red copy: replacing 8C with 9C is rejected.

Still queued: 018 `linear_pair_half_tent_admissible`, which I have checked by hand; 024 `level_sum_identity`; and 005 `dd_one_big_prime`.
