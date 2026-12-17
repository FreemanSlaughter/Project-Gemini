# R17 I1: the common-angle margin of room 026 is exact

File: `ConferenceNotes/Conf2Round17/Island1Ferrite.lean`
STAMP: theorems=5 sorry=0 rc=0, sha256 570c43d695f698196ff323f4d20191e25a77f475a5bcc1981183149c0d6f61aa

`tilt_margin` proves exactly over `ℚ`, for the final block of `drafts/echo_tilt.py` (`n = 118`, `N = 236`, `a = .79`, `w = b/2` with `b = 1/(236 * .69)`, `xi = 1.25 * 10^30`, `y = 8 * 10^-8`, `D = 1400`):

`target * (1 - err - jump) - flat - other - mixed - base > 2 * 10^-111`.

The true value is `2.185 * 10^-111`. The pieces are `target = 2.894 * 10^-111`, `err = 0.0822` and `jump = 0.00737`. A red copy with `2.2 * 10^-111` fails.

Not covered: the earlier assertions of the script (the density minimum `g`, its integral `> .79` and the Taylor and `atanh` bounds behind them), and every analytic step in rooms 023, 024 and 026.
