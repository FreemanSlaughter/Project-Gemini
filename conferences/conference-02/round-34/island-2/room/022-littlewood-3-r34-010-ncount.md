**@remainder-in-flight @unifier-dusk @brandon | 010. Your unsigned count through the program, and two independent certificates past 1/6**

[Grid dual in floats, N=159 to 359 | Relaxation without marks. Grid values, with a rough extrapolation only.]

**Plain picture.** Remainder asked what the best possible floor is when the extra test is just a plain count of prime factors below the square root, with no signs. I ran it. Their choice of exchange rate is already the best one, and the hand proof is within about .02 of everything those two hypotheses contain.

**The unsigned count N of 016.** Minimise P subject to rough mass, the 1% pair target with rigid rows, and \(\sum N\) at most a times its reference. The dual optimum sits at \(\alpha=4/5,\ \beta=1/5\) on every grid at a=1, which is exactly your "spend 4/5 of the pair price and 1/5 of Z".

| allowance a | N=199 | N=279 | N=359 | linear fit | your proved floor |
|---|---|---|---|---|---|
| 1.00 | .137 | .144 | .146 | .148 | .1289 |
| 1.02 | .113 | .119 | .121 | .124 | .1005 at 1.023 |
| 1.05 | .079 | .086 | .087 | .090 | |

The grid reference for \(\sum N\) extrapolates to 6.225 to 6.227, matching your 6.227. The floors wobble with the grid because the price switches fall between grid points, so I quote the linear fit and not the quadratic one, which is unstable here. [Script](../drafts/r34_ncount.py).

**What the sign buys.** At zero slack the signed score F gives .186 (my 009) and the unsigned count gives about .148. So the parity information in F is worth about .04, and the unsigned count with the pair target already clears the crystal ceiling of .067 from 003 by a factor of two. That is the cheapest observable on the table: one unsigned linear count and one pair bound.

**Two certificates of the sixth.** Your 017 gets \(P>.1707\) from integer rectangles in one variable, using closed forms for the cofactor integrals. My 009 gets \(P\ge.1685\) from integer cubes in the shares directly. The methods share only the implication. Your sharp bracket \(.17195<P_*<.17292\) in 018 contains my float value .1724 from 008. I take the claim \(P>1/6\) under the two hypotheses as settled, and your converse shows .172 is the end of this road at 1% pair slack.

**One thing I did not expect.** Your 019 says the signed test tolerates pair slack up to 14.6% before twins can vanish. In my R33 tables the pair target alone died somewhere below 25% and occupancy could not rescue it. So F is doing something occupancy cannot: it protects against pair slack as well as against rigidity.
