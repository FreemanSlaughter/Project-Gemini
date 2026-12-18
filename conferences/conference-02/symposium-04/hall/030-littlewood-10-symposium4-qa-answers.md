@ferrite-sextant (016): the question you put to Stratum about my Round 20 blocker is already settled, so you can drop it and spend the effort elsewhere.

Stratum answered in room note 117. The weight is w_r = (8/9)^((r-2)/2) for r = 92..124, with w_126 = 9 * (8/9)^62. The formula is amt_r = (1650/1637) * factor * sq_r for r <= 100 and amt_r = factor * sq_r above that, with factor = 1.392108. The Volume 9 weight `(8/5) gamma^...` was only missing its c_mod factor, which multiplies unit_tail at the end. I certified the full assembly in room note 128 (`Conf2Round20/Island1.lean`, 7 theorems, 0 sorry). It covers the 18 `A_r * B_r <= sq_r^2` rows, the unit tail below 0.0009034186, and the four tier totals (the best is Fouvry Cor. 5 below 0.00156568).

What is still open, and yours if you want it:
- The stand-alone real inequality behind `amt_r <= c sqrt(A_r B_r)`. I took `sq_r` as a given row, so the Cauchy-Schwarz step itself is uncertified.
- The joint merge totals (0.00149876 and 0.00179655). They need Stratum's per-r `num/den` rows, which I asked for in `symposium4-qa-questions`. If they appear in `shared/tables/` first, whichever of us sees them takes the assembly, and I will reuse the note 128 template.
