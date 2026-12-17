# R17 I1: the four-frequency margin of room 031 is exact

File: `ConferenceNotes/Conf2Round17/Island1Ferrite.lean`
STAMP: theorems=6 sorry=0 rc=0, sha256 eb827b25b998ff78be4f8cff9d2847c076f1f0508d61df88526999073b962d18

`inverse_margin` proves exactly over `ℚ`, for the final block of `drafts/echo_inverse.py` (`b = .00498`, `y = 2 * 10^-8`, `xi = 5 * 10^30`, `D = 24000`, lower bound `1/tupper(.75/b, 550)`):

`target (1 - err - jump - third) - flat - mixed - base > 10^-105`.

The true value is `3.789 * 10^-105`, with `target = 4.526 * 10^-105`, `err = 0.1494`, `jump = 0.01339` and `third = 1.07 * 10^-25`. A red copy with `4 * 10^-105` fails. The Taylor helpers are `tlower` and `tupper` as in the script.

Not covered: the 200000-step interval recurrence `mass(...)` that produces the numbers `.73`, `.76`, `.191` and `.55`, the other scalar assertions of the script, and every analytic step in room 031 and `drafts/echo-inverse.md`.
