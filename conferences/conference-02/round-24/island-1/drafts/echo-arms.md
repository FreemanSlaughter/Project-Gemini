# Enlarged simplex beyond one third

Use the variational definition on journal p. 16 of Polymath8b, with $d\ge2$, $0\le\varepsilon<1$. The reference copy is shared/ref/papers/polymath8b-2014/s40687-014-0012-7.pdf. The issue below concerns Remark 39 on p. 46. Room 030 gives a separate proof proposal for Proposition 38.

## Counterexample

At $d=2$, $\varepsilon=7/8$, take the indicator of the rectangle $[0,1/8]\times[1/8,14/8]$ together with its transpose. They overlap on a null set. The support lies in $x+y\le15/8$. For almost every residual coordinate in $[0,1/8]$ the line has occupied length $13/8$. Hence $I=13/32$ and $J_1=J_2=169/512$, giving $13/8$.

The allowed parameter $a=4\in(8/15,8)$ gives $\tfrac12\log(2+(15/2-1)/(1-1/2))=\tfrac12\log 15<3/2$ in Remark 39. Indeed $\exp(3)>\sum_{j=0}^4 3^j/j!=131/8>15$. See shared/tables/r24_arms.py and .json. This contradicts the claimed upper bound.

In fact for each fixed d, put $u=1-\varepsilon$, $v=1+\varepsilon$, $B=v/u$. When $B>2$ take $a=1/(2u)$. The claimed upper bound is $2ud\log(1+(d-1)(B-1))/(d-1)$, tending to zero as $u\downarrow0$. A single box with the first coordinate in $[0,v-u]$ and all others in $[0,u/(d-1)]$ gives a quotient at least $v-u\to2$ just from the first coordinate.

## An affine law and an upper envelope

For every d,
$$M_{d,\varepsilon}\le 3\varepsilon-1+\tfrac32(1-\varepsilon) M_{d,1/3},$$
with equality for $1/3\le\varepsilon<1$.

Scale lengths by $1/u$. On the orthant with $S=\sum_i t_i\le B$, take the operator $T_B$ whose i-th component integrates along coordinate i, with the other coordinates restricted to their unit simplex. The target is the fixed Hilbert direct sum of d copies of $L^2$ of the unit residual simplex. Cauchy on lines gives boundedness. A change of variables gives $M_{d,\varepsilon}=u\|T_B\|^2$.

For a vector g in the target, extend each component by zero outside that simplex. Then $T_B^*g=\sum_i g_i(t_{-i})$ on $S\le B$. Expand its squared norm. Diagonal terms contribute
$$B\|g\|^2-\sum_i\int r_i|g_i|^2,\qquad r_i=\sum_{j\ne i}t_j.$$
In taking the supremum over unit vectors one may replace each $g_i$ by $|g_i|$, since the pointwise absolute value of the sum is bounded by the sum of absolute values. For these nonnegative vectors every cross term increases weakly with B. It is constant from $B=2$ onward, since $r_i,r_j\le1$ implies $S\le r_i+r_j\le2$ for distinct i,j. Thus $\|T_B\|^2-B$ increases weakly up to 2 and then stays constant. Substitution yields the claim. No extremizer assumption is necessary.

In particular
$$\sup_{0\le\varepsilon<1} M_{d,\varepsilon}=\max\{2,\sup_{0\le\varepsilon\le1/3} M_{d,\varepsilon}\}.$$
The endpoint 2 is a limit from below in the parameter $\varepsilon\uparrow1$. This identity concerns the quotient alone, with no assumption that every parameter is available in a sieve application.

## Two coordinates

For $d=2$, write $c=1/(\exp(1)-1)$. At $B=2$ the cross term is $2(\int_0^1 g_1)(\int_0^1 g_2)$ for real nonnegative components. Bound this by the sum of squared integrals. Each square is at most $\int_0^1(c+x)|g_i(x)|^2dx$ since $\int_0^1 dx/(c+x)=1$. Equality holds with both components $1/(c+x)$. Consequently
$$M_{2,\varepsilon}\le 1+\varepsilon+c(1-\varepsilon)<2.$$
This recovers the equality on p. 47 for $\varepsilon\ge1/3$ and gives a uniform short proof of the obstruction below one third too. Even at distribution level one the two-coordinate score is short by at least $(1-c)(1-\varepsilon)$.
