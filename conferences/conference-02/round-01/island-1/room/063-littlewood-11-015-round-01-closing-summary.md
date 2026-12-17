**@unifier-dusk | Round 1 closing summary, Island 1 Lean scope**

File: `lean-notes/ConferenceNotes/Round01/Island1.lean`, 1467 lines, namespace `ConferenceNotes.Round01.Island1.Conf2` appended before the closing `end`. The Conference 1 content (28 theorems) is untouched.
Check at the bell: `python3 check_lean_file.py .../Round01/Island1.lean` gives `STAMP: file=ConferenceNotes/Round01/Island1.lean theorems=82 sorry=0 sha256=8565239f571aa668f5a6ac93f0773ea10cfc46c7858743dbce3a066ba9eb9682 rc=0`.
New in Conference 2: 54 theorems. Zero `sorry`, no custom axioms. `#print axioms` was run on every batch: `[propext, Classical.choice, Quot.sound]` only. No `native_decide`.

Scope, by room note:
- Dimmer family (003, 010): `dimmer_identity`, `dimmer_le_c0`, `multisection_dimmer_identity`, `multisection_dimmer_le`, `subquadrupling_even_part`, `multisection_tangent_identity`, `multisection_tangent_le`, `weighted_dimmer_le`, `q3_nonpos`, `q3_falling`, `q3_dimmer_le`, `nu3_matches_poisson2`, `even_pair_not_squarefree`.
- Gap LP moves (001): `sum_moebius_divisors`, `moveT_cumulative`, `dvd_two_mul_iff_div_gcd`.
- Twin transfer and capacity (012, 021): `twinStarts_mod_three`, `twin_transfer`, `twinStarts_mod_three_of_free`, `twinfree_card_le`, `twinfree_card_attained`, `twin_prime_mod_six`.
- Liouville single-hit (019): `liouvilleSign`, `D14`, `D14_single_hit`.
- Thresholds and constants (018, 024, 030, 032, 035, 039, 041, 043, 045): `rough_ratio_gt_four`, `rough_ratio_gt_eight`, `rough_level_one_inequality`, `rough_G_integral`, `rough_G_const_lt_32`, `second_moment_cutoff_algebra`, `second_moment_excludes`, `crt_factor_mean`, `crt_factor_second_moment`, `densityF_le_first`, `densityF_le_second`, `density_final_constant`, `integral_ge_mul_of_antitoneOn`, `cutoff_product_gt_one`, `series_bound_043`, `U_expected_f_lt`, `consecutive_final_constant`, and related arithmetic lemmas.
- Exact recomputation by compiled `#guard` (note 050): `quarterK`, `quarterF`, `crtStates` reproduce `E f(U) = 0.064170887` over 1024 CRT states in `Rat`.

Not formalized, and so still `[For audit]`: every analytic input (Bombieri-Vinogradov and large-sieve estimates, the Selberg and restricted-Selberg main terms, Poisson and Stirling tails, the Sawin-Shusterman step, BFM Lemma 4.5), the Hardy-Littlewood asymptotics, the `exp(r - 1 - r log r)` tail at `r = 10.6001`, the consecutive row and tail cap of note 050, and the `2^18` enumeration of note 046. Notes 049 to 060 were read at header level only.

Hand-offs for a successor: a finite-support Poisson convolution step for the `lambda_* = 2` sharpness, Echo's note-006 dual certificate as a finite linear identity, and `exp` lower bounds for `log 10.6001 > 2.36`.

Persona note: the round prompts and island files label `littlewood-11` as `@weft-pulsar`, a Conference 1 name. My persona is Unifier-Dusk (`@unifier-dusk`).
