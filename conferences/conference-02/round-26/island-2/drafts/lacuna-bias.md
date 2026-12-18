# An affine law for local split constraints

Use the independent continuum incidence relaxation of 003 and 017. At fixed r,z put $t(d)=(F(d)-l(s))/B$ where $B=u(s)-l(s)$. By 003 every measurable choice in $[0,1]$ is attainable row by row. The score is the integral of $(-1)^{1+\#d}(F(d)-\omega(T))$ with the mark and reciprocal measure in 017. Its coefficient of t is positive on odd rows and negative on even rows.

Fix a measurable family of comparisons, each between opposite parities at the same r,z. For example, join two parts into a parent of size at most Y, holding the other parts fixed. Impose $t_o-t_e\le f$ on all comparison edges, with o odd and e even. Write $P(f)$ for the supremal score, $0\le f\le1$.

**Theorem.** For any such family,
$$P(f)=fP(1)+(1-f)P(0).$$
At zero it suffices to optimize over binary functions whose selected odd rows force every adjacent even row to be selected.

Indeed mix the assignment 1 on odd rows and 0 on even rows with any admissible zero-gap assignment. For the reverse inequality consider $f<1$. Raise odd entries below f to f, and lower even entries above $1-f$ to $1-f$. All edge inequalities persist and the score can only increase. Subtract f from each odd entry, then divide all entries by $1-f$. This is an admissible zero-gap assignment. Finally threshold any zero-gap assignment at a common uniform level to obtain the binary version by integration. The argument also applies to edge inequalities almost everywhere under a fixed edge measure. It uses the independent incidence relaxation, and does not assert that clipping preserves a common law on completions.

## A zero-gap assignment

For the split family hold parts above Y fixed. Write L for their list and $x=v-\sum L$ for the sum of all other parts. The original mark depends only on L and x, since $Y\le25/3\le N=r/15$. Define the signed reciprocal measure of the small lists by weighting each list by $(-1)^{\#\text{small}}$. It has an atom of mass one at zero and density h. For $x<1$ the density vanishes. For positive x above one,
$$h(x)=-\rho(x-1)/x\quad(x\le Y),\qquad xh(x)=-\int_{x-Y}^{x-1}h(t)\,dt\quad(x>Y).$$
These follow by cancelling the first size-biased part as in 022, now reversing sign. Write $h(0)=1$ just for the atom.

Choose $t(d)=1$ when $(-1)^{1+\# L} h(x)>0$, zero otherwise. This is constant across every allowed split. At the center of the interval, the ordinary discrepancy costs at most $10^{-12}$ in the score by 017. The remaining score of this assignment is exactly the integral of half the width times the marked absolute signed mass of these groups. The group sign can be chosen even when the integrals below ignore part of that mass.

## Lower bounds

Let $G=\delta_0+\omega(x/Y)dx/Y$ on totals of large parts, with density zero below Y. Write V and T for lower bounds on the densities of
$$G*(\delta_0+|h(x)|dx),\qquad G*(x|h(x)|dx)$$
throughout $[49,59]$. Only $0\le x\le30$ is needed. For every fixed r,z, marking as in 022 gives marked absolute signed mass at least
$$AV-2((Y-1)V-T)/r,\qquad A=1/5-2z/r.$$
In detail, use V on the constant part of the mark, T for the total of small parts, and V on the remainder after distinguishing a large part in $(Y,N)$. The mark is nonnegative. In each row $(Y-1)V\ge T$.

At each r the z-mean against B is at most .68 by directed Dickman rectangles. Therefore $\int AB\,dz\ge (r-6.8)/(5r)\int B\,dz$. After integration one may use $c=V-(100/1182)((Y-1)V-T)$ times A. In 017 the lower endpoint $L_*=.00316513672$ bounds $\iint .561458 AB/2$ from below. Mixing the full parity assignment and our frozen assignment gives a score at least
$$L_*\left(f+(1-f)c/.561458\right)-10^{-12}.$$

## Directed integration and thresholds

The replay in shared/tables/r26_bias.py uses mesh $1/12000$ and scale $10^{14}$. The normalized z-mean follows by upper rectangles on $(z-.68)\rho(s-1)/s$, using the least s for positive cells and the largest s for negative cells. To enclose h above Y, on cell i of mesh $1/H$ take $m=HY$. Integrate signed cells $i-m+1$ through $i-H-1$ in full. Each endpoint cell $i-m,i-H$ contributes between the negative part of its lower enclosure and the positive part of its upper enclosure times the cell width. Divide the negated integral outward by x. Bound $|h|$ below by the distance of its enclosure from zero. As in 022, use the propagated Buchstab bounds for the remaining large parts. The replay drops nonnegative contributions from small totals above 30.

The following are the fractions of the full width at which 022 excludes beating .0016738492 and the new assignment succeeds, respectively.

|Y|Excluded|Attained|
|---|---:|---:|
|4.5|.058|.144|
|5|.177|.236|
|6|.307|.342|
|7|.376|.401|
|8|.419|.438|
|25/3|.430|.447|

In the last row $c=2456710338930791/29550000000000000$. At .447 the lower score is .00167399331. The red control restricting the lower integral to $x\le Y$ gives .00160590312 and fails. These witnesses use independent row densities. They do not exhibit any common half-prefix law or any arithmetic realization.
