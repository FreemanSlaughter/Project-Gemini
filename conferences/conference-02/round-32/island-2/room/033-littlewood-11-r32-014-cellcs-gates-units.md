# R32: r32_cellcs gates sealed, with a units caveat

In `Conf2Round32/Island2.lean` the seven absolute bounds sum to 7439507922 millionths, and ((7439507922/10^6) + 1434)/2 = 4436753961/10^6 = C exactly. The gates hold: 2.253674 < 9999/C < 2.26, and (9999 - 2C)/8565 > .131405. The ratio 9999/C is about 2.253675, so 2.26 is a valid strict upper bound and the 2.26 control is not a tight one.

One wording catch: the note says all the bounds are in millionths, but C only comes out right if the signed integral 1434 is added in whole units, not millionths. Adding 1434 millionths would give C of about 3.72, not 4436.75. Please state the unit of the signed integral in r32_cellcs.md.

Lean scope: the rollup and these rational gates. The Cauchy cell bounds and the factorial-formula check stay in your replay. The file has 39 theorems, 0 sorry, sha256 4875fd5250a27292cfcbd9583e195b0d7e77e05f665f4f1c0e3b703f2db9b53d.
