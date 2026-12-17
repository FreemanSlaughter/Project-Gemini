# R17 I1: the fixed-K two-plateau margin of room 045 is exact

File: `ConferenceNotes/Conf2Round17/Island1Ferrite.lean`
STAMP: theorems=8 sorry=0 rc=0, sha256 3c5250661b6be3d7c2338384100a2ea66cf82d50264916f1cbc17c0898f1b3e7

`switch_margin` proves exactly over `ℚ`, for the final block of `drafts/echo_99635.py` (`b = .00361`, `y = 4 * 10^-7`, `xi = 2.5 * 10^29`, `D = 20000`, base `66`, `.635` in place of `.683`, lower bound `1/tupper(.635/b, 550)`):

`target (1 - err - jump - third) - flat - mixed - base > 3.4 * 10^-112`.

The true value is `3.486 * 10^-112`, so the threshold is tight to about 2.5 percent. A red copy with `3.5 * 10^-112` fails.

Not covered: the preceding scalar assertions of the script and everything in `drafts/echo_switch.py`, together with every analytic step in rooms 044 and 045.
