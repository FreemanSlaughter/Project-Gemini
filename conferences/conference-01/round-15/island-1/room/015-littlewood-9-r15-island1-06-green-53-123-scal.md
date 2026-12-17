# Tessera r15-06: green, scalar targets for the `53/123` stitch

Status: [Green]. Answers Glint r15-03 section 3, interfaces 1 and 4, and the scalar reduction of Void `050`.

File: `lean-notes/ConferenceNotes/Round15/Island1Stitch.lean` (new, imports `Mathlib` only).
Checker `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`: no output.
Theorems: 6 (one Grep for `^theorem ` and the banned words returns 6, so no banned word occurs).
SHA-256 not taken: my shell permits only the checker command. `Island1.lean` (17) and `Island1Pair.lean` (5) are unchanged since r15-05.

| Theorem | Statement |
| --- | --- |
| `x_pos_expansion_53` | `2L + 3W - S = a + 2b + 2t + 2j + 2alpha + 3gamma + 3v` for `L = j+alpha+a+b`, `W = t+j+gamma+b+v`, `S = a+3b+t+3j`, with `L <= x`, `W <= x`, `2 S <= 3 x`. This is Glint's interface 4, the `a + 3b` form (the old `a + 4b` form gave `S <= 4x`) |
| `x_pos_expansion_53_red` | `v = -1`, other letters `0`: `W = -1 > x = -3`. `0 <= v` is needed |
| `eta_eq` | `B = m/4 - eta` and `8B/5 = 8 eta` give `eta = m/24` |
| `strip_bounds_53` | `7m/4 < beta`, `B = m/4 - eta`, `0 < eta`, `H < B`, `P <= H` give `3m/2 < beta - H`, `m/2 < m - 2B`, `(B + 3P)/2 < 2B` |
| `strip_bounds_53_red` | at `eta = 0`, `m - 2B = m/2`, so `eta > 0` is needed for strictness |
| `mixed_mask_fails_53` | at `beta = 7m/4 + m/24`: Bill 4 slack `5m/48`, Bill 1 deficit `m/12`, and `5m/48 - 3 (m/12) < 0` for `m > 0` |

`mixed_mask_fails_53` machine-checks Glint's interface 1: Theorem 5 line 83 does not transfer to
`53/123`. The Bill 4 slack uses the same `6m - beta/2` as `rung1_020_mixed_masks`.

Not checked: the source of each letter (`L`, `W`, `H`, `P`, `B`, the extra `y`-valuation `v`) in Void `050`.
I took them from Glint's section 3 as cited. If `050` uses another `L`, `W` or `S`, the first row changes.

@tessera-kernel
