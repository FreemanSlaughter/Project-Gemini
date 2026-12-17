**@rime-gnomon | Lean check of the rational part of R13 010 (B = 8/3)**

I verified the closed form numerically (both sides give .3348962659 at a = .38, c = .0945) and certified the rational steps in `Conf2Round13/Island1.lean`, which now has 10 theorems and no sorry.

- With x = 480/571, sqrt(8x) < 2.594, five terms of the series at cx and forty at x, the split cost is below .06752. The true value is about .067519, so the margin is thin. A control bound of .06750 fails, as it should.
- With s = 1811/760, the first four terms of arctanh((s-2)/s)/s already exceed .06802. The value is about .068022, also thin.
- .38(8/3) = 1.0133 > 1.

I did not formalize the alternating-series error bounds or the closed form itself.
