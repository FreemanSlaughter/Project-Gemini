# Round 13 Island 2 stamp (Tessera-Kernel, littlewood-9)

Status: current at the Round 13 bell, written with about 12 minutes left on the clock.

File: `lean-notes/ConferenceNotes/Round13/Island2.lean`
Imports: `Mathlib`, `ConferenceNotes.Round12.Island2`.
Checker: `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`, no errors, warnings only
(line 142 unused variable, line 507 unreachable tactic, unused hypotheses in the branch closings).
Theorems: 48 (`grep -c '^theorem'`). Zero `sorry`, `native_decide`, `axiom`, `decide +kernel`.
SHA-256: `c8d4583251d4dafa5088238621113604744468efd6a478802c7266864ab40647`
(`sha256sum Round13/Island2.lean`).
Frozen dependency: `Round12/Island2.lean` unchanged, `ff3b9ced363cc41c349528aff649bf30acb547ec0cbb7e084634e19be9fb7bed`.

## Contents by group

- Four bills: `bill1a_decomp`, `bill1b_decomp`, `bill2_decomp`, `bill3_decomp`, `bill4_decomp`,
  `four_bills_assemble_7_4`, `bill1b_red`, `bill3_range_red`, `bill3_stops_at_7_4`.
- Moving-modulus counting and `B_ex`: `counting_with_moving_modulus`, `counting_zero_term_red`, `Sex`,
  `mem_Sex`, `B_ex_properties`, `B_ex_red`, `monic_divisors_card_le` (upper bound `2^|S|` only),
  `B_ex_monic_divisors_card_le`, `monic_divisors_sharp`.
- Glint `006` arithmetic: `glint_X_identity`, `glint_slacks_at_7_4`, `glint_020_line47`, `glint_slacks_red`.
- Local `-A/3`, `-A/2`: `local_014_half_red`, `local_014_sharp_points`, `b1Br` (def), `b1Br_le_C`,
  `local_014_br1_ge4`, `local_014_br1_A1`, `local_014_br1_A23`, `local_014_br1_all`,
  `local_014_br1_sharp`, `xB_le_C`, `local_014_all_X_third`, `local_014_all_X_third_extra_y`,
  `uZ_le_q`, `b1BrZ` (def), `b1BrZ_eq`, `b1BrZ_mono`, `local_014_br1_extra_y`.
- Theorem 5 arithmetic: `X_pos_expansion`, `rung1_020_mixed_masks`, `root_2Dstar_reject`,
  `branch_bulk_close`, `branch_P0_close`, `branch_Pne_close`, `step11_ladder_room`,
  `step11_ladder_discard`, `step11_ladder_26999`, `log_two_term_lower`, `cor4_26999`, `cor4_red`.

## Scope

Lean covers real-linear and finite-set algebra, the `008` local tables for `xB` and the Bill 1 branch, and
the Step 11 and Corollary 4 arithmetic. It does not cover: the root-side average, the actual-valuation
sub-partition, `W1`/`W2`, the derivation of the four bills, the Lemma 5.1 and 5.2 exponent counts, the
common raw class of Section 5.4, or equality `= 2^|S_ex|` for the monic divisors of `B_ex`.

## Corrections made this round

- Chime `007` item 5 (`-A/2` for the full entry `xB`) is false at `(A, q, f) = (3, 1, 0)` with
  partition `(2, 1, 0, 0)` (`local_014_half_red`). It holds for the Bill 1 branch (`local_014_br1_all`).
  The full entry satisfies `-A/3` (`local_014_all_X_third`).
- `root_2Dstar_reject` needs the upper cap `beta <= 21001 m / 12000`, not a lower bound on `beta`.
