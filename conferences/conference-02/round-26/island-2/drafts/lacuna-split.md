# One split pairs the two divisor signs

Use 003 and 014's continuum strip with the linear mark. Sizes are in log-p units. For $125\le r\le126$, $0\le z\le1$, set
$$v=7r/15-1+z,\quad s=r/30-z,\quad T=r/2+s,\quad N=r/15.$$
Let $F(d)$ be the total completion mass at the row d, after stripping the same common r as in 003. Thus $l(s)\le F(d)\le u(s)$, ordinary mass is $O=\omega(T)$, and the width is $B=u(s)-l(s)=2\rho(s-1)/s$. Each d has total v and parts at least one. The score integrates $(-1)^{\#d+1}(F(d)-O)$ against ordinary reciprocal divisor measure times
$$m(d)=1-2v/r+(2/r)\sum_{x\in d,\,x<N}x$$
and $dr\,dz$. A split replaces one part y by two parts at least one summing to y. Always orient the difference as $F(d_{odd})-F(d_{even})$.

**Main consequences for a score above .0016738492.**

* Even restricting to splits with $y\le25/3$, the oriented difference must exceed $.23 B$ on a set of positive paired measure. Here $y\le N$ so the mark itself is unchanged off the null boundary. With $y\le6$ some difference must exceed $B/60$.
* With all splits allowed, a uniform ceiling $.528811 B$ is impossible. A ceiling $.528840 B$ permits a witness in the independent relaxation. In absolute units the corresponding pair is .034777 and .034779. These two brackets hold also if imposing the ceiling only on adjacent odd and even **length means** at each $(r,z)$, averaged using marked divisor measure.
* The local upper tests apply to a common law obeying the row bounds. The witnesses have no cross-divisor consistency requirement.

## Coupling

At fixed total x, ordinary reciprocal measure on unordered lists of k parts at least one is $\prod dt_i/t_i$ on their sum simplex, eliminating one differential, divided by $k!$. Order the parts by sampling without replacement proportional to size. With remaining totals $x=x_0,x_1,\dots,x_{k-1}=y$ (y is the last part), the ordered measure is
$$\frac1x\prod_{i=1}^{k-1}\frac{dx_i}{x_i},\qquad x_{i-1}-x_i\ge1,\qquad y\ge1.$$
The size-biased probabilities cancel all part denominators.

At each ordered list leave a fraction $\rho(y-1)$ for its shorter partner. Pair the rest by replacing the last part y with $(y-u,u)$, using the unnormalized density $\rho(u-1)du/u$ on $1\le u\le y-1$. By the Dickman equation this has total $1-\rho(y-1)$. The new ordered measure is exactly the reserved fraction of the longer list. The only unpaired mass is $\rho(x-1)/x$ at the singleton. Forget the ordering after pairing.

Apply this separately to the constant mark piece $(1-2v/r)$ at $x=v$, and to each tagged part w below N, which costs $2\,dw/r$ and stays fixed while pairing the rest at $x=v-w$. This last decomposition follows by marking one occurrence, canceling its reciprocal factor. Total marked mass W and unmatched mass E are
$$W=(1-2v/r)\omega(v)+(2/r)\int_1^N\omega(v-w)dw,$$
$$E=(1-2v/r)D(v)+(2/r)\int_1^N D(v-w)dw,\qquad D(x)=\rho(x-1)/x.$$
Since $v-N>30$, $E<2/29!$ by the Dickman integral recurrence. Each pair contributes exactly its mass times the oriented difference. The pair measure has mass $(W-E)/2$ counting pairs once. The same identity applies after replacing F by its marked length means since that replacement preserves the score.

## Global ceilings

For a nonnegative oriented ceiling C depending only on r,z the optimum under 003's independent rules is within $10^{-12}$ of
$$\iint W\min(C,B)/2\,dr\,dz.$$
Indeed the pair identity gives the upper bound. Set even rows at l and odd rows at $l+\min(C,B)$ for the lower witness, attainable by 003. Each unmatched row costs at most one in absolute value, including the correction for omitted pair mass the error is at most $2E$ pointwise. This proves the brackets for $C=\lambda B$ or $C=\Delta$.

## Only small parents

For $Y\ge2$ the unmarked mass of pairs whose shorter list ends with $y\ge Y$ is bounded by the mass J(x) of **all** ordered lists ending there. The first size-biased step gives
$$xJ(x)=1_{x\ge Y}+\int_Y^{x-1}J(t)dt,$$
with empty intervals zero. On $[Y,Y+1]$ one has $J(x)=1/x$. On $[Y+1,Y+2]$,
$$J(x)\le(1+(x-Y-1)/Y)/x\le R_Y=(1+1/Y)/(Y+2).$$
This last bound propagates to all larger x by integrating $(xJ(x))'=J(x-1)$ from $Y+2$ one unit at a time.

Take $Y\le25/3$. Since $v-N>Y+2$, after marking, the exceptional pair mass is at most $R_Y A$, where $A=1-2v/r+2(N-1)/r=2/15+2s/r$. With ceiling $fB$ on small parents and no extra constraint elsewhere, the score is at most
$$\left(f+(1-f)2R_Y/.561461\right)U+10^{-12},\qquad U\ge\iint .561461 A B/2\,dr\,dz.$$
This uses $W\le.561461 A$ from CB24 031. It suffices to bound the average oriented difference over small-parent pairs at each r,z when the average exists. The two local claims use $(Y,f)=(25/3,.23),(6,1/60)$. At .24 the same certificate misses.

## Exact gates

Replay shared/tables/r26_split.py with cb24_halfwidth.json. Use $.561458 A\le W\le .561461 A$ from the stored Buchstab enclosure. At fixed s the r interval has endpoints $p=\max(125,30s)$ and $q=\min(126,30(s+1))$. Its length is affine on each 1/120000 cell. Bound the r-average of $A=2/15+2s/r$ below by midpoint and above by trapezoid. Each ratio of affine functions takes its extrema at cell endpoints. Then integrate the length exactly. Use outward left and right rectangles in $x\rho(x)=\int_{x-1}^x\rho(t)dt$, moving the final right endpoint to the left side for lower bounds. Monotonicity encloses $B/2$ or its truncation by $\Delta/2$.

In units of $10^{-11}$ the untruncated integral lies in [316513672,316530149]. The normalized upper and lower tests give 167384625 and 167385090 respectively against target 167384920. Absolute tests give 167382851 and 167385647. The local upper bounds are 166902838 and 166965460. The .24 red control gives 168846049.
