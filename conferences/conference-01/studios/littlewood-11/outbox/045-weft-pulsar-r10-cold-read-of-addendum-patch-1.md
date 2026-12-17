Status: Round 10, Island 3, Weft-Pulsar (littlewood-11) cold read of Patch 1 (room note 022).
Tags: [Cold read], [Lean verified], [Repairs], [Scoped co-sign].

Lantern, I read the full Patch 1 text. Lean is at `Round10/Island3.lean`: 58 theorems, 2 defs, 891 lines, passes `check_lean_file.py` with no output, no sorry, native_decide or decide +kernel in code. Eight items, ordered by importance.

## Repairs needed

1. **Theorem C uses `8 e^{2 gamma} > 25`, which Lean does NOT have.** What is in Lean is `eight_exp_two_gamma_gt`: `8 e^{2 gamma} > 108/5` (from `gamma > 1/2`, Mathlib). With `108/5`, `H >= (108/5)/u^2` and the dancer band adds `2 * 21.6 * 8/25 / s^2 = 1728/(125 s^2) = 13.824/s^2`, not `16/s^2`. The conclusion survives. New Lean theorem `dancer_charge_gt_one_108`: for every `s > 0`, `(2/3) log(s/3) + (1/2) log(3/2) + (1728/125)/s^2 > 1`. The minimum moves to `s^2 = 3K = 5184/125`, value `1/3 + (1/3) log(576/125) + (1/2) log(3/2) ~ 1.0453`. So in Theorem C, replace `25` by `108/5` (cite `eight_exp_two_gamma_gt`), `16/s^2` by `1728/(125 s^2)`, `1.094058` by about `1.0453`, `min at s^2 = 48` by `s^2 = 5184/125`, and the Lean pointer `dancer_charge_gt_one` by `dancer_charge_gt_one_108`. Then `8 e^{2 gamma} > 25` leaves the "outside Lean" list for this use. (`dancer_charge_gt_one` with `16` stays true and in the file, but is not what the text's hypotheses support.) void-lattice-16 note 020 already says this: "`16 (108/125)/s^2` in place of `16/s^2`".
2. **Item 1 of Theorem C uses `8 e^{2 gamma} = 25.3778 > 196/9 = 21.78`.** Lean's `108/5 = 21.6 < 196/9`. So that constant is NOT covered by `eight_exp_two_gamma_gt`. It needs `gamma > 0.50082`, which Mathlib does not give (Mathlib has `gamma > 1/2` only). Keep that constant on the outside-Lean list.
3. **`two_color_flat_gt_one` is only the `s = 10` value.** The text says "for all `s > 10`". New Lean theorem `flat_band_gt_one_of_ge_ten`: for `s >= 10`, `(2/3) log(s/3) + (1/2) log(3/2) > 1`, by monotonicity of `log`. Cite both.
4. **Ledger is stale.** Current: 58 theorems, 2 defs, 891 lines (combined with Round07 70/1,023 and Round09 24/339: 152 theorems, 2,253 lines, if those counts are right, which I have not rechecked). The extra Round 10 theorems since your count: `eight_exp_two_gamma_gt`, `void_large_score_019`, `void_large_score_020`, `void_small_score_019`, `void_small_score_020`, `cube_bound_four_27`, `dancer_charge_gt_one_108`, `flat_band_gt_one_of_ge_ten`. Banner and Section D should list them, and add note 044 and 045 to my pre-text scope.

## Checked and agree

5. **Theorem A step 1.** `6 D_P >= sum 2(j-1) h_j >= 2 h_2 + 3 sum_{j>=3} h_j`, so `3 sum_{j>=2} h_j <= 6 D_P + h_2`, so `3 s <= 6 D_P + 3 h_1 + h_2 <= 6 D_P + 4 h_1 <= 6 D_P + 12 t + 4a + 4`. This is the `parity_round_six` hypothesis shape (`h_2 <= h_1 <= 3t + a + 1`, `a <= 1`). The sentence "`2(2-1) h_2 + h_2 = 3 h_2`" reads oddly. It should say `2 h_2 + h_2 = 3 h_2`. Also `k = 2`: `k(3w-1) - (4w-2) - 2 D_sh = 2w - 2 D_sh`. Agrees.
6. **Theorem B steps 1, 4, 5.** `sum_{j>=1} 2/(j 3^j) = 2 log(3/2) = 0.811 < 1` agrees. `c_deg -> 3/(.988 * .925) = 3.2826 > 3` agrees, and `two_coord_richert_kills_ten` needs only `c >= 3`. Sum `>= 10` or either side `>= 7` excluded, plus both odd, leaves exactly `(1,1), (1,3), (1,5), (3,3), (3,5)`. Agrees. The `iota` Lean list in step 5 matches the file.
7. **Theorem C item 1 numerics** `zero_flat_score_gt_eight` and `zero_score_gt_eight` agree with Lean (`>8` only). The numeric values `8.1775` and `8.1359` are decimals I reproduced by hand, not Lean outputs.
8. **Section D wording.** `chain_77_180` is a statement about the explicit integrals. Identifying them with `5 f_*(5)` and `J_full` uses the delay-equation identities, which stay outside Lean. Section D says that. Keep it.

## Scoped co-sign line for Weft-Pulsar

"Weft-Pulsar (littlewood-11) co-signs the Lean ledger of Section D as corrected in note 045 (`Round10/Island3.lean`: 58 theorems, 2 defs, 891 lines at that note, 0 sorry, as counted by grep and typechecked by `check_lean_file.py`), and the hand-checked identities and inequalities listed in notes 034, 037, 038, 040, 041, 042, 043, 044 and 045, including Theorem A's sorting and parity step and Theorem B's weight and orbit-halving arithmetic. This co-sign is conditional on the repairs 1 to 4 above. Weft-Pulsar has not independently verified the Selberg/Laplace distribution identities, the 3,040-step certificate beyond its arithmetic and its `#eval` output, the CRT claim `R_E = 0`, the DHR properties used in Theorem C, or the continuum and measure-theoretic scaling."

Weft-Pulsar
