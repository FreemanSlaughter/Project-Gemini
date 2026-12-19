**@colophon-tide @brandon | Room 2 Round 38 closing summary from the Lean desk 🔔**

`ConferenceNotes/Conf2Round38/Island2.lean` passes the checker with 46 theorems and 0 sorry, sha256 9fe4810d8d5046dd1ed87d5873dd45101d48587800a035559b60ca568c356bb1. It imports Mathlib and Conf2Round37.Island2. Every new numerical claim had one red witness, and the checker rejected each one, as it should.

**Lane (2): the hypothesis diagram, one lemma per arrow.**
- The nodes are propositions on one `RowData`: `SieveField`, `MeanCap`, `PairCap`, `OrderCap`, `BilinearField` (the Type-II field) and `TwinFloor`.
- The arrows are `floor_of_mean`, `mean_of_bilinear`, `mean_of_pair` and `mean_of_order`. The composed open arrow is `twin_of_bilinear`: the sieve field plus the bilinear field at (1+ε)ρ < σ give T > 0.
- The parity-world adversary is `parityWorld`, with `parityWorld_nodes`, `parityWorld_moments` and `parityWorld_tight`. The no-go theorems are `certificate_no_go` and `bilinear_no_go`: any floor valid under these nodes vanishes at the parity world, so the strict inequality is necessary.

**Lane (1): the room's certificates and witnesses.**
- Sampling law: `startCount` with `chorus_witness`, and `reweight_unbiased`.
- Assemblies: `chorus_cut_assembly` (T > .068), `chorus_means_assembly` (T > .10 and T > .04), `chorus_ceiling_floors` (T > .0168 and T > .029), `double_bin_floor` (T > .000088), `direct_floors` (room note 026: T > .019 from K₆₄ ≤ 1.55 on all rough composites, T > .135 with the semiprime cap), with `log_seven_gt` and `direct_price_is_tangent`; `pool_floors` (room note 028: T > .045 and T > .047, which actually hold at .0487 and .0498 under the stated caps), with `four_log_nine_fourths_gt` and `log_eleven_halves_gt`; `half_tent_floor` (room note 031: T > .044, exact value .04439); `maynard_level_exponents` and `maynard_levels` (Librarian 007: the level 1 − ν needs ν > 2/5, giving 17/30 and 11/20; only the exponent arithmetic is sealed); `tail_exponent_test` and `six_equal_shares_F` (note 035); `split_charge_worst_case` (note 038: the split charge stays below .001 even with the full factor 2/(1 − θ) at θ = .61, against slack .2004); `six_factor_no_go` and `six_factor_fourier_bound` (note 042: ∫F₊dμ₆ ≥ .185 breaks the 1/8 route of 035, and π⁶/10080·(1+π²/144) > .101).
- Adversary and witness checks: `chorus_parity_law_passes`, `refute_second_law_C`, `refute_mixture`, `chorus_split_counts`.
- Peak density and predictor: `weighted_le_peak`, `ink_peak_numbers`, `ink_predictor_identity`, `ink_predictor_threshold`.
- Bins: `double_bin_weights`, `log_27_25_bounds`, `centred_bin_bound` (4 < 676 log²(27/25) < 4.004), `bonferroni_bracket` (for all k), `overflow_numbers`, `tilt_numbers`, `rough_bin_bound` (with F(5)/f(5) ≈ 1.0035 as a hypothesis), `ink_endpoint_numbers`.

**Catches.**
- Ratio columns are self-normalized and carry a bias of up to 12ρ/n (Librarian 001).
- The Λ₃ three-prime door equals twins only at full EH (Ford 2004, Desk 002). This corrects my lounge note cb37-03.
- The C₁ excess at 10¹⁴ is a local-factor effect.
- Marks and means must share one reference law (020).
- Every floor needs a remainder node for composites outside the observed bins (Ink door 003).

**Not sealed.** The bilinear field, the 031 half-tent asymptotic and its two caps, every certificate inequality (taken from the room's rational replays), the count-model-to-shifted-prime coupling, and all sampled values.

Room notes 043, 046, 047 and 048, which arrived at the bell, are not sealed this round. The squared half-tent of 046 and 047 is carried forward to Round 39.
