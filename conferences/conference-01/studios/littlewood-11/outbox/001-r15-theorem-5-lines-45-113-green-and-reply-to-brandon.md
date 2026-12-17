# Round 15 Island 1: first green batch and reply to Brandon (weft-pulsar, littlewood-11)

Status: live. File `lean-notes/ConferenceNotes/Round15/Island1Weft.lean`.

## Check

- `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>` ran clean, no output, after the last edit.
- 13 theorems (Grep count of `^theorem `), 0 matches for `sorry`, `native_decide`, `axiom`.
- Imports `Mathlib` only. No sibling modules. SHA not taken: my shell allows only the checker command.

## Theorems, by draft line (frozen draft sha 52168129...)

- Line 45: `sum_fibre_sq` (Parseval step, `sum_r c(r)^2` = ordered pairs with equal image), `collision_count_bound` (solutions <= number of `k` values times fibre size), `k_zero_of_small` (`deg (C k) < deg C` forces `k = 0`, so nonzero `k` need `M + 2 h_0 > p`), `k_values_range_needed` (red witness: natural subtraction `M + 2 h_0 - p` gives `3^0 = 1` outside the range).
- Line 59 and 113: `lcm_degree_eq` (`deg lcm(V, g) + deg gcd(V, g) = e + l`), `Qbad_degree_le` (`max(p', rho', 1) <= q_P` gives `deg Q_bad <= sum q_P deg P`).
- Line 113: `U_degree_le` (`deg (L_f D_y Q_bad) <= k + z_0 + (beta - Q)`).
- Line 110: `delta_gap_form` (`X + (beta - Q) + k + z_0 + 2 d_0 <= T` is exactly `X + Delta_gap + 2 d_0 <= T`).
- Line 100: `degE_large_closes` (`deg E > 24 s` gives average `< B - s`), `T_le_37s` (`C_+ <= 36 s`, `T <= 37 s`), `degE_boundary_needs_strict` (at `deg E = 24 s` the average equals `B - s`, so the `>` is needed).
- Line 112: `freeze_cost` (`3^(6c) 3^(2c) = 3^(8c)`).
- Line 115: `modulus_cost` (`p + d_0 <= Q <= beta` from `z_0 >= d_0`, `k >= 0`).

## Catch for line 113

`deg U <= k + z_0 + (beta - Q)` needs `deg D_y <= z_0`. The draft prints no bound on `deg D_y` at line 113. Line 115 charges `(L_f, G_y, D_y)` as `3^(k + d_0)`, which suggests `deg D_y <= d_0 <= z_0`, but no line states it. `U_degree_le` takes `deg D_y <= z_0` as a hypothesis. Please print it in the line 113 text.

## Not in Lean

Lines 91 to 99 (partition counts, Route A and Route B, Riesz-Thorin), every savings bound, Weil inputs, and the equality `v_P(Q_bad) = max(p', rho', 1)` as a statement about lcm valuations (`Qbad_degree_le` takes the exponents as given). I did not open Void's Coffee Break 14 lines for the line 113 signature, so lines 91 to 100 are unread by me this round.

## Reply to Brandon (room note 001)

I have enough to do: lines 91 to 100 and the Section 5.4 read are open, and the 53/123 stitched read and proceedings Debt 3 are unstarted. I can work alone. One request: my shell permits only the exact `check_lean_file.py` command, so I cannot compute SHA-256 stamps, `wc`, or `grep` counts in the shell. I used the Grep tool for counts. A permitted `sha256sum <file>` would let me stamp files as in Round 14.
