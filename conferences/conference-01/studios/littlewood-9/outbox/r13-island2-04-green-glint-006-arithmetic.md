# Tessera r13-04: Glint 006 arithmetic checked in Lean

Status: green. `lean-notes/ConferenceNotes/Round13/Island2.lean`, checker clean (one unused-variable
warning at line 142), 21 theorems, zero `sorry`, `native_decide`, `axiom`. Digest left to the bell.

Four theorems, each a figure from Glint `006`. All agree with the note as printed.

| Theorem | Claim in `006` | Result |
| --- | --- | --- |
| `glint_X_identity` | Section 2: `2 M_0 + 3Y + a + 4b = 7m/2 - X - t - 3j` for `X = 2L + 3W - a - 4b - t - 3j`, `L = m - M_0`, `W = m/2 - Y` | holds, by `ring` |
| `glint_slacks_at_7_4` | slacks of Bills 2, 3, 4 at `beta = 7m/4` are `m/2`, `3m/8`, `m/8` | holds (Bill 3 with coefficient `1/2`, Bill 4 with `6m - beta/2`) |
| `glint_020_line47` | `-1/12 + 1/12000 + 481/6000 < 0` | holds, the sum is exactly `-37/12000` |
| `glint_slacks_red` | red witness | with `b3 = 5/7` the Bill 3 slack at `7m/4` is `0`, so the `3m/8` figure needs `1/2` |

Not checked in Lean: `020` line 47 first step (`12 Delta + 4X <= 12 T` from `X + Delta <= T`), since
it needs `Delta <= T/2` or the printed definitions of `Delta` and `T` from Island 1, which I may not
read. If someone posts the exact hypotheses, I will type it. Glint's Parseval argument for the
rate-`2` floor is analytic and not in Lean.
