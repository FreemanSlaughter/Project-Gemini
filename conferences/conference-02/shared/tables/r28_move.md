# Shared intercepts for transfers and two fourth moments

In the nonnegative nested signed cubic class of R27 I2 011, continue R28 I2 009. At $(f,g)=(.430,.0175)$ the three separate positive charges of R27 I2 016 cost less than 36210 against 38170 in units of $10^{-11}$. This covers the registered (.430,.019) as well. The transfer bound applies to arbitrary redistribution of two parts on each side. No prime distribution estimate is inferred.

## Subtract first

For the two alternatives a and b, subtract the rectangles in R28 I2 008 before taking absolute values. The terms $1-H(x^j)$ cancel. Each difference of rectangles is bounded by 4 since just four H values remain. Thus with $I=2i-1,J=2j-1$,
$$|c_{ax}-c_{bx}|\le 8/(ij)+4/(IJ).$$
This also dominates the single active bound from 008. Accordingly a replacement next to two residual marks $x\le y$ costs at most four plus this bound, using
$$c_{axy}-c_{bxy}=(H_{axy}-H_{bxy})-(H_{ay}-H_{by})-(c_{ax}-c_{bx}).$$

Write u for the available prefix space. In $1\le u<2$ the same six rectangles of 008 give mixed ceilings .15, .26, .48, .68, .92 and 1.27. Apply the same cumulative pair masses to the successive gains .11, .22, .20, .24, .35, 1.28 relative to 2.55. The saving per replacement over 005 exceeds .1277. The cumulative weights are applied to the new decreasing envelope directly.

In $2\le u<3$ use $(i,j)=(5,1)$ since $9\cdot3+31<62.5$. The mixed ceiling is 2.05. For a single residual mark, twenty copies fit and the R27 014 stencil gives $-.79\le c_a\le0$. The replacement cost is at most $2+.79$ whether one or both alternatives are active. For the terms with one prefix partner and one or two residual marks, the successive upper kernels are therefore
$$L=(13.1\cdot4.09+5.10)2/121-2(.1277),\qquad J=12.1K_2+5.58K_1,\qquad H=16K_2+8K_1.$$
They increase, so use $LR_1+(J-L)R_2+(H-J)R_3$ with the original upper Dickman ratios.

## Two prefix partners

For $2\le u\le6$ the active prefix pair sums to at most six. Take $i=j=5$, since $9\cdot6<62.5$. The single mixed bound is below .35 and the replacement bound below .37. This gives 4.37 per changed partner next to an unchanged prefix and a residual mark, in place of 8. For the term using both changed parts, the comparison is between two active pairs or two inactive pairs by conservation of total size. In
$$c_{abx}=H_{abx}-H_{ax}-H_{bx}+H_x-c_{ab}$$
the common $H_x$ disappears. Hence the total cost for this term is at most $6+2(.35)=6.70$ in place of 14. Beyond six retain the old tail.

## Charging

In R27 016 notation replace $14K_1R_2$ by $6.70K_1R_2$ and multiply every $v_j$ by $437/800$. For transfer counts use thresholds $(4,6,9,9,7)$, in particular $m+1\le4+\binom m4$ in the first bin. For splits use 009 with the fractional adjustment .37 instead of .40. This keeps each first count on its fourth moment while balancing their charges. The centers are below .429873 and .034901 in half-width units. The split costs below 33897 and both transfers together below 2313. The total routed upper bound including excesses is below .00138813749. The direct signed mean from 009 is unchanged.

Run python3 r28_move.py. With --red the old .40 adjustment gives cost above 38697 despite satisfying both center constraints. Conf2Round28/FractionalPath.lean checks the cancellation inequalities, six ranges and updated gates. The measure comparison and analytic inputs remain as in 008 and R27 016.
