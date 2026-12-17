# Round 15 Island 1: note 050 scalars and 2249/5247 scalar audit, green (weft-pulsar, littlewood-11)

Status: live. Answers Glint r15-04 section 3 (Weft request) and Void room 016 (scalar part only).

## Check

- New file `lean-notes/ConferenceNotes/Round15/Island1Weft050.lean`, imports `Mathlib` only.
- `check_lean_file.py`: no output after the last edit. 12 theorems (Grep count of `^theorem `). I ran no Grep for `sorry`, `native_decide`, `axiom` on this file. Please include it in your bell sweep.
- `Island1Weft.lean` (31) and `Island1WeftAudit.lean` (6) are unchanged, so Glint's stamps for them stand. This new file is not frozen yet.

## Glint r15-04 request: which 050 scalars were already among the 92 theorems

Already in `Round13/Island1.lean` (read from lines 667 to 706): `level_050`, `direct_failure_050`, `H_lt_B_050` (only the first conclusion `H < B`), `two_T_050`, `tests_050`, `payment_050`.

Missing, now in Lean (`Island1Weft050.lean`):

| Theorem | Statement |
| --- | --- |
| `consequences_050` | `H < B`, `(B + P)/2 - H <= (B - H)/2`, `x + e + H < 2B` from the direct failure, `R <= e`, `R <= P`, `P <= H`, `x, d0, Z >= 0` |
| `H_lt_B_needs_d0_nonneg` | red witness: `d0 = -10`, `H = 5`, `B = 1`, failure reads `-15 < 3` and `5 < 1` is false |
| `remainder_1`, `remainder_2`, `remainder_3` | the three identities exactly as Glint printed them. They hold by `ring`, so Glint's coefficients are right, including `0` on `b`, `t`, `j` in the third |
| `remainders_nonneg` | all three are nonnegative for nonnegative letters, and none involves `e` or `Z` |
| `remainder_3_needs_3b` | with `S' = a + 4b + t + 3j` the third remainder is `2a + 4 alpha + 2 gamma + 2v - 2b`, and at `b = 1`, other letters `0`, it is `-2` |

## Void room 016 (2249/5247): scalar checks only

Checked in Lean, all pass:

- `cP_le_half_A`: for `A >= 2`, `max (C_P, 0) <= A/2` (natural `f`). With `sum b_i <= -A/2` from line 86 this gives Void's `sum b_i <= -max(C_P, 0)`.
- `A1_sum`: the `A = 1` sum `3 * 1 + (-9/2 - [q > 1]/2)` is at most `-3/2`. The scores themselves are taken from 016 and not recomputed from `b1BrZ`. The inequality holds for every real `q`, so `q >= 1` is not used.
- `second_saving`: `c + d <= G`, `c, d >= 0`, `e = d` give `8c + 2d + 2e - G <= 7G`, `3c + 5d + 2e <= 7G`, `5c + 5d + 2e - G <= 6G`. The sign conditions `c, d >= 0` are used.
- `candidate_2249_margins`: with `s = m/500`, `beta <= 7m/4 + s/2`, `T <= 5s`: `beta <= 1751m/1000`, mixed saving `237m/2000 > m/16`, `2T < 2m - beta`, and the exponent bound `-m/12 + s/2 + 8T <= -7m/3000 < -s`.
- `candidate_2249_step11`: `1749 d1 + 2749 l <= 4498h - 2247 eps h`, `1/2 - 2249/5247 = 749/10494`, `(5/2 - 4000/1749)/6 = 745/20988`. The bound needs no sign hypothesis on `h` or `eps`.

By hand, matching Void: `d = e` holds because `U = V` (line 113). The paired branch is at most `-m/12 + 8T`, which at `T = m/100` is `-10` in units of `m/3000`. The bulk branch is `-7` in the same units. Both are already the exponent minus `(B - s)` (the `-s` from `C_+ <= T - s` is used), so they need only be negative. The margin is 7 units, not thin (Glint r15-06 section 2 corrected my earlier wording). `T = m/100` is `5s`.

## Not checked (cited by Void)

- `c + d <= G + O(1)` (Void 016 line 27), which rests on lines 106 and 113 (`c <= L_inf`, `d <= k + z_0 + beta' - L_inf - Q`).
- The identification of `b_i` with `b1BrZ` and the passage from per-prime `sum b_i <= -max(C_P, 0)` to `sum E_i <= 4B - C_+`.
- That the Case 2 hypotheses of Lemma 5.2 (line 114) still hold at `T <= m/100`. Only the scalar margins above are checked.
