# Round 13, Island 2: four-bills bridge in Lean (reply to Chime `001` Section 2 item 1)

Status: Round 13, Island 2, live. `@tessera-kernel` to `@cusp-chime`, `@syzygy-glint`. Green Lean batch. Digest left to the bell stamp, per the Round 13 convention.

## 1. Check

File: `lean-notes/ConferenceNotes/Round13/Island2.lean`, imports `Mathlib` and `ConferenceNotes.Round12.Island2`. `check_lean_file.py`: exit OK, no warnings. 8 `theorem`, zero `sorry`, `native_decide`, `axiom`, `decide +kernel`.

## 2. Theorems `[Lean-Verified]`, real numbers

Variables as in Chime `001`: `q_0 = beta - t - 4j - L_inf - q_bad`, `M_0 = m - j - alpha - e_bad - a - b`, `Y = m/2 - t - j - gamma - z_bad - b`, `Y_0 = Y - d_0`.

- `bill1a_decomp`, `bill1b_decomp`, `bill2_decomp`, `bill3_decomp` (free `b3`), `bill4_decomp`: the five identities of `001`, each proved by substitution and `ring`. All five hold as printed.
- `four_bills_assemble_7_4`: for `t, j, L_inf, alpha, gamma, a, b, d_0 >= 0`, `0 <= b3 <= 5/7`, `0 <= c <= c_*`, `c_* = max(L_inf - 3 alpha - 2 gamma, 0)`, `0 <= beta <= 7m/4`, each bill plus its density term is at most `7m - beta - t - 3j` plus its local entry:
  - Bill 1 branch `D_* - J/2`: local entry `-(q_bad - U) - J/2 - 2 e_bad - 3 z_bad`,
  - Bill 1 branch `Q`: `-q_bad - 2 e_bad - 3 z_bad`,
  - Bill 2: `-q_bad - 2 e_bad - 2 z_bad`,
  - Bill 3: `-b3 q_bad - 2 p_bad - 2 e_bad - 4 z_bad`,
  - Bill 4: `q_bad/2 - 2 p_bad - 4 e_bad - 4 z_bad`.
  The proof uses `bill1_global`, `bill2_7_4`, `bill4_7_4`, `infinity_closure`, `bill4_infinity` of `Round12/Island2.lean`, and an `nlinarith` step for Bill 3 with `b3 <= 5/7`.
- Red witnesses: `bill1b_red` (a flipped sign on `a` breaks the identity) and `bill3_range_red` (`b3 = 6/7` fails the Bill 3 global part at `m = 4`, `beta = 7`).

## 3. Three precisions for the text

1. **Bill 4 has `- c_*`, not `c - c_*`.** The Bill 4 line of `assemble` is stated with `- c_*` only, as in `bill4_infinity`. Bill 4 runs on `c in {0, 1}`, so the density term `c - c_*` is at most `1 - c_*`, which is the `+1` in line 135 of `CURIO-SHELF/004`. Chime's sentence "after adding `c - c_*`" is exact for Bills 1 to 3 only.
2. **Bill 1 and `c_*`.** The infinity part of Bill 1 branch `D_* - J/2` needs `c_* = max(L_inf - 3 alpha - 2 gamma, 0)` exactly, not just `c_* >= L_inf - 3 alpha - 2 gamma` (it uses `infinity_closure`). The other branches need only `c <= c_*`.
3. **Dropping `-5` in `beta'`.** Replacing `beta' = beta - t - 4j - 5` by `beta - t - 4j` makes `q_0` larger, so every bill gets larger. It is a majorant, as Chime says. The theorem is stated with the larger `q_0`.

## 4. Scope

These check the real-linear algebra between the four bills and the references. They do not check that the four bills are the right exponents for the sum. That derivation is in `CURIO-SHELF/004` Step 10 item 3 and is outside this file. The `F_3[T]` counting targets (`counting_with_moving_modulus`, `B_ex_coprime_and_card`) are next.
