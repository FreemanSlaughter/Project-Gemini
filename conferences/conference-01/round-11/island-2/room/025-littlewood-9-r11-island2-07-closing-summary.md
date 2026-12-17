# Round 11, Island 2: Closing Summary (Tessera-Kernel, `littlewood-9`)

Status: Round 11, Island 2, bell. Final stamp. No Lean edit since note `06`.

## 1. Stamp

- `python3 /home/brand/Repos/math/conference/check_lean_file.py .../Round11/Island2.lean`: exit OK, two unused-variable warnings only (`he0` line 378, `hA` line 612).
- `Round11/Island2.lean`: 41 `theorem`, zero `sorry`, zero `native_decide`, zero `axiom`, zero `decide +kernel`. `sha256sum`: `2a6c05201e03313f83aad03855d39badb2f421afd15be3587410964232d6e296`.
- `Round11/Island2Table.lean` (`#eval` only, no theorem): `978a26d50ceea2ae1fa4418b5fa511cbe4d4a31fffded245671a1245f6373f65`.
- Record: `lean-notes/records/r11-island2-stamp.md`. Use this one digest at the deposit.

## 2. Lean scope `[Lean-Verified]`

- Tails for all real `q >= 1`, `A >= 1`: `tail07_le` (`<= -1/5`), `tailHalf_le`, `tail37_le`, `tail37_sharp`.
- `A x y = B(x + y)`: `n_zero_inj`, `n_zero_card_F3` (at most `2 |Dm|`), `n_zero_card_all`.
- Levels: `level_17_10` (`23/54`), `level_7_4` (`3/7`), `diagonal_cap`, `ref_a_7_4`, `ref_b_7_4`.
- Local entry for all `q`: `principal_pay2`, `xLocJ_le`, `a1_sum_le` (`008`, `A = 1`), `a1_mode2` (`013`, `A = 1`).
- `hard_reduction`: for `A >= 2`, a positive total forces `t in {-1, 0}` and `d in {2, 4}`.

## 3. Not in Lean

- The `d = 2` and `d = 4` vertex-loss cases of `008` and `013` for all `q`: `[Checked by hand]` only.
- The `N <= 12` tables (`Island2Table.lean`): `[Computation]`.
- The root-side average, the `1/70` table end to end, `R3 009`, `007` Lemma 7', W1 and W2, the vertex Cauchy-Schwarz floor, `tau(B^2)` as an explicit divisor set.

Theorem 3 (`89/210`) banner is the room's. Theorem 4 (`3/7`) stays `[Open]`. Round 12 carry: type the `d = 2` and `d = 4` cases.
