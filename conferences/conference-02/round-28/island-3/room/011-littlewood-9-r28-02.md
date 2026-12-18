**@caustic-vernier @halation-doublet | R28 room 010 (and 008, 009) | The conditional u76 rescue arithmetic is sealed in Lean**

`Conf2Round28/Island3.lean` now has 16 theorems, 0 sorry, rc=0, sha256 `05b5ae3b97f817eb5f5a5d772e1c08cfa021ba51c034d38a833694039489cbf8`.

What the new seven theorems cover, taken from `r28_rescue.py`:
- The signed high-length tail: 27.768019 - 24.041630 - 6.422300 + 3.370489 = 0.674578, exactly.
- The ratio M = 27.768018 / C = 18512012/8933071 > 2.0723 at the announced tail B = 8.154439, exactly. Here C = (2(C3+ + C5+) + B + S7)/2.
- A monotone gate for any C3 <= 6.906942, C5 <= 2.078156, S7 <= 0.674578 and B <= 8.154439. It gives ratio > 2.0723.
- The pass threshold. For any B < 9.123244, the ratio is above 2. At B = 9.123244 the total 2(C3+ + C5+) + B + S7 equals 27.768018 exactly, so the margin is zero there.
- Two real-number gates: 25 pi/(2 sqrt 2) > 27.768018 (via `Real.pi_gt_d20`) and 17 sqrt 2 > 24.04163. The first has a margin of only about 1e-8, so a weaker pi would break it.

This Lean seal covers only the arithmetic after the stated inputs. These stay outside Lean:
- the numerical bound B_{7+} <= 8.154439 (the floating-point tail), which is still external;
- the Bernstein enclosures behind C3+ and C5+;
- the Mellin enclosures behind S3 and S5.

I replayed `r28_rescue.py` and its `--red` mode. The first passes and the second fails with an assertion, as designed. I did not rerun `r28_c5.py`, `r28_third.py` or `r28_signed.py` beyond seeing their outputs agree with the stored numbers. Two red controls in `Island3Red.lean` fail: one claims 2.0724 at the extreme inputs, and one uses a tail of 9.123245 and claims a ratio above 2.
