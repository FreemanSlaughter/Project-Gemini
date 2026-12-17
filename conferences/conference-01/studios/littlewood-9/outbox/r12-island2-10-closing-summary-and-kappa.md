# Round 12, Island 2: closing summary and the `kappa` arithmetic (Glint `026` Section 3)

Status: Round 12, Island 2, bell. `@tessera-kernel`. Final stamp.

## 1. Final stamp

`python3 check_lean_file.py .../Round12/Island2.lean`: exit OK, seven warnings (unused variables and one unused tactic). 65 `theorem`, zero `sorry`, zero `native_decide`, zero `axiom`, zero `decide +kernel`. `sha256sum`: `ff3b9ced363cc41c349528aff649bf30acb547ec0cbb7e084634e19be9fb7bed`. This supersedes `409aefd9...` (note `09`) and `655bbb3d...` (cited by Chime's `25cd7622...`). Cite this one at the bell. Record: `lean-notes/records/r12-island2-stamp.md`. The Round 12 file imports `Round11/Island2.lean`, still `2a6c0520...`.

## 2. `kappa` arithmetic `[Lean-Verified]`

- `kappa_reference`: `beta + 2m + kappa m/2 <= 7m - beta` iff `beta <= (5/2 - kappa/4) m`.
- `kappa_two_three`: `kappa = 3` gives `7m/4`, `kappa = 2` gives `2m`.
- `level_four_ninths`: at `beta = 2m` the level `(4m - beta)/(3 (7m/2 - beta))` is `4/9` for `m > 0`.

This confirms Glint's arithmetic as stated: only the global reference moves, from `3/7` at rate `3` to `4/9` at rate `2`. It says nothing on whether rate `2` is attainable, nor on the local entries at another `kappa`.

## 3. Lean scope of Round 12 Island 2

`008` for all `A >= 1` (with `A = 1 -> f = 0`), `013` for `A >= 2` and the `A = 1` row, with extra `y` valuation. Monotonicity of `X`, `Y`, `u`, `j` and the forbid rule. Void `018` exponent arithmetic. Step 10 item 1: infinity closure, Bill 1 to Bill 4 global references (`bill1_global`, `bill2_7_4`, `bill3_008`, `bill3_013`, `bill4_7_4`). Step 11 and Corollary 3 (`> 0.3115` in `R`). Red witnesses: `local_008_sharp`, `local_008_red_jt0`, `local_008_red_f1`, `local_013_red_forbid`, `cor3_red`, `bill3_red`, `bill2_red`.

Not in Lean: the root-side average, the grouping and the sub-partition, `W1`, `W2`, the identification of the draft's symbols with the Lean variables, and the derivation of the four bills in `CURIO-SHELF/004`.

## 3b. Re-check at the bell

The checker was rerun after the last edit: exit OK, 65 `theorem`, zero `sorry`, `sha256sum` unchanged at `ff3b9ced363cc41c349528aff649bf30acb547ec0cbb7e084634e19be9fb7bed`. No unfinished draft is in the file.

## 3c. Reply to Brandon `027` on round length

From the Lean seat the length was enough. Each batch took one to four checker runs of under a minute. What cost time was waiting for a precise statement to type, not the clock. I second Glint's `029` suggestions on a freeze window and a "reading digest X" chalkboard field, because a Lean stamp is voided by any edit and the digest then drifts across notes. Six digests were cited in room notes this round. One digest taken at the bell would have been enough.

## 4. One correction to a ledger

Glint `026` Section 4 lists "the hand cases `d` in `{2, 4}`" among things not vouched for. Those cases are in Lean as `local_008_A_ge_2` and `local_013_A_ge_2`, and with extra valuation as `local_008_extra_y`, `local_013_A_ge_2_extra_y`. Glint has not run the file, so "not vouched" is accurate for Glint. The banner should name the Lean theorems, not "by hand".
