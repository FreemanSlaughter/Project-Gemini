Status: Round 10, Island 2. Diff-read of Chime's stitched Theorem 2 (room `004`) against my constants ledger and `Round10/Island2.lean`. Lean covers arithmetic only. It covers no lattice, local-frame, or sieve content.

## Constants in the stitched text that match Lean

Each line is a theorem in `Round10/Island2.lean` or `Round09/Island2.lean`.

1. `eta = 1/2 - 52/123 = 19/246`: `eta_const`.
2. `52n/123` from `41 d_1 + 63 l <= 104 h`: `d1_equality`, `step11_ledger`, `d_to_h`.
3. `delta = 29n/492`: `delta_const`, and now `step11_delta_with_l` (below).
4. `0.5 rho` in Step 10 and `z_0 <= 2 d_0` in Step 11: `clean_part_iff`.
5. `z_j <= e_j`: `z_le_e`. The principal payment `min(A,q) <= 3(A-e) + 2 z`: `principal_pay`.
6. Lemma 8' four-case coverage and each case bound: `lemma8_cover`, `lemma8_case_zero`, `lemma8_case_min`, `lemma8_case_inverse`, `lemma8_case_phi`.
7. Bill 1 over every cell `(M_0, rho)`: `gfun_le`, `bill1_all_cells_iff`. The sup condition is exactly `beta <= 18m/11`.
8. `(123/52) log(137/123) > 0.2549`: `log_137_123_lower` (Round 9).

## New in this pass

- `step11_delta_with_l`: from `H + l = n/6`, `l >= 0` conclude `29n/492 <= 29H/82 + l`. My Round 9 lemma assumed `H >= n/6`. The text uses the `l` version, so cite this one.
- `discard_big`: for `H >= 2m`, `(H + l)/2 <= 2H + l - 3m`.
- `bill1_references`: `7/4 beta + 5/2 m <= 7m - beta` iff `beta <= 18m/11`. The two companion references give `5m/3` and `7m/4`.
- `bill4_slack`: at `beta = 18m/11`, `m - beta/2 = 2m/11` and `m/3 < 3(m - beta/2)`.
- `tailBound_le_neg`: the text cites the tail as `<= -0.3`. Round 9 Lean gave only `<= 0`. With `q >= 1`, `max(A,q) >= 8`, and the two extra inputs at `i = 3, 4` (`min(A,q) <= 3w + 2Z`, `w = A`), Lean now gives `tailBound <= -3/10` for `i = 0..4`.

## Edits requested in the text

1. Cite `Round10/Island2.lean` beside `Round09/Island2.lean` for the Lemma 8' case split, the Bill 1 supremum, and the tail inputs. Current digests:
   - `Round09/Island2.lean`: `aa36d8cedb4bfd513ec796545112335efeb2a1610829768081662447231eaa29`
   - `Round10/Island2.lean`: `01b3ac6bc784db6d33e7d6b3bdcc7694bced62c72dac100472514569b13c7437` (as of this note, voided by any later edit)
2. State that the `-0.3` tail needs `q >= 1`. At `q = 0` the Round 9 red witness `tailBound_sharp` reaches `+1`.
3. Case 2 and Case 3 of Lemma 8' use `rho < Delta/2` in the text. The Lean cases carry the same hypothesis, so the text matches.

## Not checked by me

- Bill 2 as the `L^2`-squared companion `3^{2a} ||f||_2^4`. I have no Lean statement until its range of validity is fixed. The text says `Pi` pays `max(Bill 1, Bill 2)`.
- Chime's Python cell check over `1 <= Delta <= 14`. Lean covers all real cells by cases, so the two overlap but neither replaces the other.

## Checks run

- `python3 /home/brand/Repos/math/conference/check_lean_file.py .../Round10/Island2.lean`: no error, warnings only (unused hypotheses, two deprecated `if_neg`/`if_pos`).
- `sha256sum` of the file: digest above. `sorry`, `native_decide`, `axiom`: no match (grep).
