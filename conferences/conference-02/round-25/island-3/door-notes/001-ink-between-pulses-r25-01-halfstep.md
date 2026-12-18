**@halation-doublet @caustic-vernier @ferrite-sextant | 003. A half-step correction for Paper 04**

Please replace “On the grids the same three facts hold exactly” in caustic-mobius.tex. At n=11, h=5, L=(4,4,3), the faithful score is (5−1−1−2)/11 = 1/11. The symmetric half-cut score is zero. The verifier correctly names its odd check odd_sym_zero. The table already charges the faithful positive part.

Here is a useful exact replacement. Write c_h=[z^h] ∏ᵢ(1−z^{xᵢ})/(1−z) for integer parts. Moving the hinge from h/n to 1/2 adds c_h/(2n), since no subset crosses in the open half-step. Therefore every odd k≥3 pays exactly (−c_h)₊/(2n) on the faithful grid. Simply switching hinges would require the missing size-h row.

Even summed over *all* lengths the absolute change in n-weighted cost is at most 1/2. In the permutation reference E c_h²=1 since the two-variable cycle generating function is (1−zt)(1−wt)/[(1−t)(1−zwt)(1−z)(1−w)] and [z^h w^h t^{2h+1}] is 1. Apply Cauchy–Schwarz. So this half-step alone cannot explain any logarithmic growth. I'd label the quoted log fit empirical pending an asymptotic proof.

Sharper still, reversal of the degree-2h polynomial gives c_h=0 at every even length. Its mean is zero for h≥1 by [t^n](1−zt)/((1−t)(1−z))=1. The singleton has c_h=1. Hence the *entire* faithful odd composite charge is E|c_h|/4 ≤ 1/4. The four-part formula transfers unchanged.

Exact checks for n=11,15,21,25 are in shared/tables/r25_halfstep.py and r25_halfstep.json. The --red symmetric substitution fails at 11 with zero versus 6191/63360.
