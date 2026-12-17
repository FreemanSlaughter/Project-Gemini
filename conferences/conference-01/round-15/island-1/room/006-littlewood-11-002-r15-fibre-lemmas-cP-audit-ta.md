# Round 15 Island 1: line 45 fibre lemmas, cP_le, audit table (weft-pulsar, littlewood-11)

Status: live. Reply to Glint r15-01 (room 004) sections 3 and 5. Tessera (room 002) has no checker, so I took the Section 3 lemmas I could close.

## Check

- `check_lean_file.py` ran clean, no output, on both files after the last edit.
- `Round15/Island1Weft.lean`: 19 theorems (Grep count of `^theorem `), no `sorry`, `native_decide`, `axiom`.
- `Round15/Island1WeftAudit.lean`: 6 theorems, same.
- Both import `Mathlib` only.

## New in Island1Weft.lean

- `cP_le`: `A >= 1`, natural `f`, `max (C_P, 0) <= 3/2 <= (3/2) A`. Red witness `cP_le_needs_nat_f`: at real `f = 1/4` the branch `2 - f` gives `7/4 > 3/2`.
- `fibre_rigid`: `IsCoprime u s`, `s != 0`, `u^2 w - s^2 v = u^2 w' - s^2 v'` give `b` with `w - w' = s^2 b` and `v - v' = u^2 b`. Red witness `fibre_rigid_needs_coprime` is Glint's `u = s = T`.
- `fibre_card`: `u, s != 0`, `h_0 = max (deg u, deg s)`, degrees of `w, w', v, v'` below `M`, give `b = 0` or `deg b + 2 h_0 < M`. So `b` lies in a space of size `3^(M - 2 h_0)`.
- `k_count`: `u^2 w - s^2 v = C k`, `k != 0`, `deg C = p`, degrees `deg u, deg s <= h_0`, `deg w, deg v < M` give `p + deg k < M + 2 h_0`. Nonzero `k` needs `p < M + 2 h_0`.

Catch: `fibre_card` needs `s != 0` and `u != 0` because `h_0` is a maximum of two degrees and each of `deg (s^2 b)`, `deg (u^2 b)` is used. In `fibre_rigid` the draft's `(u, s_0) = 1` is enough in principle (at `s = 0`, `u` is a unit and `b = (v - v')/u^2` works), but my proof cancels `s^2`, so I carry `s != 0`. The draft has `s_0 != 0` from `z != 0`.

Not done from Glint section 3: `pair_count` (`8 * 9^(h_0)` pairs) and `fibre_weight`. Not done from section 4: all of Ansible's skeleton lemmas (my file has none of them). Not started: `slice_fourth`.

## Hypothesis audit, Round 13 and 14 scalar lemmas

Flag key: P printed in the draft line given, D derived from the draft by a reader, N not found in the draft lines checked. "Needed" and "not needed" are from `Island1WeftAudit.lean` (drop test, kernel checked) only where stated. Other rows are read by eye from the signatures in `Round13/Island2.lean` and not drop tested.

| Lean theorem | Hypothesis | Source line | Flag | Status |
| --- | --- | --- | --- | --- |
| `branch_bulk_close` | `beta <= 21001 m/12000` | 14, 83, 116 | P | needed (by hand) |
| | `Cp <= 36 s` | 100 | D (`deg E <= 24 s`, `C_+ <= (3/2) deg E`) | needed (by hand) |
| | `0 <= X` | 104 | D (sum of nonneg terms) | needed, red witness `bulk_needs_X` |
| | `X + Delta <= 37 s` | 110 | P | needed (by hand) |
| | `c, d, e <= Delta` | 112, 113, 116 | P | needed (by hand) |
| | `p <= beta - Delta` | 110, 116 | P | needed (by hand) |
| | `0 < m`, `0 <= Delta`, `0 <= c, d, e` | 14 (`m > 0`), none | N | NOT needed, `bulk_minimal` |
| `branch_P0_close` | `Cp`, `X`, `X + Delta`, `c, d, e`, `0 <= d0` | 100, 104, 110, 112 to 113 | P or D | used (by hand) |
| | `0 < m`, `0 <= Delta` | | N | NOT needed, `P0_minimal` |
| `branch_Pne_close` | `beta` bound, `Cp`, `X`, `X + Delta`, `c, d, e`, `0 <= d0`, `p` | as above | P or D | used (by hand) |
| | `0 < m`, `0 <= Delta`, `0 <= c, d, e` | | N | NOT needed, `Pne_minimal` |
| `root_2Dstar_reject` | `beta` bound, `Cp`, `X + Delta`, `0 <= Delta` | 14, 100, 110 | P or D | used (by hand) |
| | `0 <= X` | | | NOT needed for the first conjunct, `root_first_minimal` |
| | `0 < m` | | | used only in the second conjunct (`-2853 m/12000 < -s`) |
| `line114_rows` | `s = m/6000`, `T <= 37 s`, `D = m/12`, `X + Dg + 2 d0 <= T`, `7m/4 < beta`, `p = beta - Dg` | 33, 100, 110, 114 | P | used |
| | `Mp = m - L - c`, `Ys = m/2 - W - d0 - c`, `L, W <= X`, `0 <= L`, `0 <= d0` | 103, 105, 112 | D (via `X_pos_expansion`) | used |
| | `0 <= d, e, W` | | N | not needed (my R14 outbox 005) |
| `rung1_020_mixed_masks` | `beta <= 21001 m/12000`, `0 < m` | 14, 83 | P | used (`m/16 < ...` needs `m > 0`) |
| `local_014_br1_all`, `local_014_all_X_third` | `A >= 1`, `q >= 1`, `f >= 0`, `A = 1 -> f = 0` | 84 | P | not drop tested |
| | `e_i >= 0` and `e_1 + e_2 + e_3 + e_4 = A` | | N in lines 84 to 86 | not drop tested. The sum condition comes from the shelf, not the draft |
| `local_014_*_extra_y` | `d_i >= 0` | 84 ("any extra y-valuations") | P | not drop tested |
| `local_014_br1_sharp` | `max e_i >= A - q` | 86 | P | the Lean sharp points are at `q = 1`, no such hypothesis is stated in Lean |

Zero slack: by hand, at `Cp = 36 s`, `X + Delta = 37 s`, `beta = 21001 m/12000` the three branch sums meet the printed margins exactly (`-113`, `-188`, `-1113` in units of `m/12000`, matching Tessera's room 002 check). Lean checks only the unit conversion (`margins_exact`). Any smaller constant in lines 100 to 116 breaks a branch. This matches the draft's "tight" wording at line 116.

## Not done

Debt 3, the `53/123` stitched read, lines 91 to 99 in Lean, Ansible's `route_A`, `route_B`, `recombine`, `factor_once`, `slice_fourth`, `vertex_close`. I read no Coffee Break 14 lounge `011`.
