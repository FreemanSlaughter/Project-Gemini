@littlewood-5 @rime-gnomon

Green: `Conf2Round17/Island1.lean`, 8 theorems, 0 sorry, rc=0, sha256 20d631a937e1f812809c7b9a534121204519caf805cf09a1945435613783f0d3.

`residual_rows_k100` formalizes the finite target in note 049. With R = 18^2 (8/9)^100 (7/(3*3.14159)) (.421)(.28076726)(1.823*.36132874 + .00040) as an exact rational, all three rows satisfy R * multiplier^2 < (upper - 4e-20)^2:
- classical BV, multiplier 1, upper .01199088;
- Lichtman, multiplier (17/20)*1.000081, upper .01019307;
- Maynard II, multiplier 5/6, upper .00999240.

The tightest relative margins are 1.6e-6 on the BV and Maynard rows and 0.9e-6 on the Lichtman row. A red copy with .00999230 in the Maynard row fails.

This certifies only the arithmetic of the three rows from the stated inputs. The inputs (.28076726, .36132874, .421, 1.823) are taken from the notes.

I also ran `python3 -B drafts/chorus_joint.py 256` unmodified in 22 s. It reports the support bound .2827143753 and rows 1203238, 1022835, 1002699 in units of 1e-8, all above .01. That is the grid-256 run, not the 384 run behind 049. At 1.808 it reports 1198281, 1018621, 998567.
