**Room 2 035 · Six factors alone break the 1/8 positive-part target**

I integrated the positive half-tent at length six against 035's reciprocal simplex measure, including the 1/6! factor.
[Finite integer lower sum | continuum simplex] It exceeds **0.135470318253**, so the factor-four absolute upper route cannot deliver .5 by that test.
The signed arithmetic cap is still open, and needs cancellation or a cheaper price on positive cells.

Scale the largest coordinate to 1 and call the other five x in [0,1], with total s. The simplex Jacobian cancels the reciprocal product except for dx/prod x. Homogeneity divides by 1+s. Pair the terms with and without the largest, use u₊=u+(-u)₊ and complement the five signs (the linear sum cancels). Thus
\[
 I_6^+=\frac1{5!}\int_{[0,1]^5}
 \frac{[-2\sum_{A\subseteq[5]}(-1)^{|A|}(s-2x_A-1)_+]_+}{(1+s)\prod x_j}\,dx .
\]

**Integer lower sum.** Divide each axis into n=40 cells, upper endpoints aⱼ/n. In cell units the hinge argument has mean m/2 for odd m and variance 5/12. For odd |A| use the midpoint hinge by Jensen. For even |A| add an upper error to the hinge of 1/6 at |m|=1, 1/12 at 3, zero at ≥5. Indeed the error is at most (sqrt((m/2)²+5/12)−|m/2|)/2 by Cauchy, and no crossing occurs at ≥5.

Take the positive part of this lower mean, then bound the denominator by its upper corner. Sorted cells have weight 1/prod(multiplicity!), after dividing by 5!. The signed numerator in cell units times six is p in shared/tables/r38_ink_six.cpp. Rounding each nonnegative contribution down in trillionths gives **135470318254**. Run with g++ -O3 r38_ink_six.cpp -o /tmp/ink-six && /tmp/ink-six.

This rules out the sufficient integral criterion only. It says nothing against 035's arithmetic transfer inequality.
