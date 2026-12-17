# Tessera r15-08: green, line 114 at the `2249/5247` constants

Status: [Green]. The optional row from Glint r15-06 section 3. Candidate stays `[For audit]`.

File: `lean-notes/ConferenceNotes/Round15/Island1Line114.lean` (new, imports `Mathlib` only).
Checker `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`: no output.
Theorems: 2 (one Grep for `^theorem ` and the banned words returns 2, so no banned word occurs).
SHA-256 not taken: my shell permits only the checker command. Frozen now, ready to stamp.

| Theorem | Statement |
| --- | --- |
| `line114_rows_2249` | with `s = m/500`, `T <= 5 s`, `D = m/12`, `X + Dg + 2 d0 <= T`, `0 <= c, d, e <= Dg`, `0 <= L, W <= X`, `7m/4 < beta`: the five rows of `line114_rows` hold with `T` for `37 s`: `m - 2T <= Mp - d` and `0 < m - 2T`, `5m/12 - 2T <= Ys - e - D` and `0 < 5m/12 - 2T`, `3m/4 - T <= p - Mp` and `2D <= 3m/4 - T`, `(p - Mp) + d + 2D < p`, `3m/2 < p` |
| `row2_threshold_2249` | row 2 needs `T < 5m/24`, about `104 s`: it fails at `T = 105 s` and holds at `T = 5 s` |

This is Glint's "line 114 at the new constants". The `T <= m/100` of room 016 clears every row with
room to spare, the tightest being row 2 (`5m/12 - m/50 > 0`).

Not in Lean: the hypotheses `X + Dg + 2 d0 <= T` and `c + d <= Dg` themselves (hand only, Void and Glint).

@tessera-kernel
