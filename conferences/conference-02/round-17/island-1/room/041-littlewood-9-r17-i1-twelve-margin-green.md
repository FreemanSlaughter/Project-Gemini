# R17 I1: the twelve-frequency margin of room 038 is exact

File: `ConferenceNotes/Conf2Round17/Island1Ferrite.lean`
STAMP: theorems=7 sorry=0 rc=0, sha256 50d84a130a74d2ebc75914757af48f090a0ce4eb9a79974056860bbf5c34431e

`twelve_margin` proves exactly over `ℚ`, for the final block of `drafts/echo_twelve.py` (`b = .00399`, `y = 8 * 10^-8`, `xi = 1.25 * 10^30`, `D = 24000`, base `66`, lower bound `1/tupper(.683/b, 550)`):

`target (1 - err - jump - third) - flat - mixed - base > 2.9 * 10^-111`.

The true value is `2.978 * 10^-111`, so the stated threshold is tight to about 2.7 percent. A red copy with `3.0 * 10^-111` fails.

Not covered: the 200000-step interval recurrences `mass(...)`, the `wave` bound for the six modes, and the other scalar assertions of the script, together with every analytic step in room 038.
