# Which positive weight profiles force cap two?

[Elementary analysis | Nonnegative continuum half projection with decreasing nonnegative occurrence coefficients and conditional variance tests on tiny low lists]

Use [027's projection and notation](r28_power.md). A profile is a finite list of positive weights. Allow a family of profiles, with arbitrary deletion of positions, reordering and rescaling. For a tiny low list require
$$E_T[(b+\textstyle\sum_i w_i X_i)^2]\ge0$$
for every allowed profile placed on distinct positions outside T, every real b and every conditioning set T. Other positions have weight zero. The Boolean variables satisfy $X_i^2=X_i$, and $E_T X_A=p(T\cup A)$. As in 027 the full projected density is nonnegative at every arity almost everywhere, and $0\le p(S)\le p(U)$ for $U\subseteq S$ on low lists.

**Theorem.** These tests force projected density at most two a.e. exactly when, for every integer $B\ge2$, a single allowed profile and a scale $t>0$ satisfy both
$$\#\{i:t\le w_i<2t\}\ge B,
\qquad \sum_{w_i<t/B} w_i\ge Bt.\tag{1}$$
The two conditions need the same profile and the same t. Failure allows pointwise excess on the open 255 patch from [034](r28_both.md). The theorem concerns pointwise density, without an integrated C126 conclusion.

## Sufficiency

As B grows, subdivide $[t,2t)$ into $\lfloor\sqrt B\rfloor$ equal pieces. One piece contains a growing number of weights of ratio tending to one. Thus all finite uniform tests follow by deletion, scaling and continuity. A countable sequence of profiles suffices throughout, so almost-everywhere quantifiers cause no problem.

In [027's power inequality](r28_power.md), fix l old slots and u. Choose l weights in that piece and scale their minimum to $u/l$. Each tends to $u/l$. The tail in (1) now has total at least $Bu/(2l)$ and maximum at most $u/(Bl)$. Take just enough tail terms to reach one. Their total tends to one, and for each fixed degree d the total weight of terms with a collision among fresh draws tends to zero by the union bound over pairs. The conditional tests for the expansion of $Z^d(b+Z)^2$ are allowed by deletion. Thus the limiting power inequalities in 027 hold unchanged. They imply the cap.

## Necessity

Suppose (1) fails for some B. Use [034's uniform mixture](r28_both.md) with
$$0<\alpha\le10^{-6},\qquad [ (6+3(13/4)^2) B+7/3]\alpha<1/2.$$
Recall its all-arity conclusions from 034 and [031](r28_uniform.md). With tiny cutoff $1/32$, on k nonempty tiny positions the coefficient is $\alpha^k(1-2s)^{k+3}/(2(k+1))$, where s is total length. The six intervals and marked singleton and pair coefficients of 034 give an open patch of density $2+\alpha/8$. Mixed coefficients vanish. All low p are decreasing and nonnegative. Only the variance estimate changes.

After setting aside the half mixture with zero and conditioning on k positions, keep 034's notation $n=k+3$, $0<c\le\alpha$, normalized lengths $x_i>0$ with $\sum x_i<1$, $a_i=c(1-x_i)^{n+1}$ and $v\ge1/(3n^2)$. Put
$$D=\sum_i w_i^2 a_i,\quad M=\sum_i w_i a_i,\quad X=\sum_i w_i a_i x_i.$$
By 034 and 031 the variance is at least
$$(1/2-7c/3)D+vM^2-2MX.$$
Ignore the empty support. Put $W=\sqrt{D/(Bc)}$ and split the weights into intervals $[t,2t)$ with $t=2^jW$, $j\in\mathbb Z$. Call an interval dense if it has at least B entries, sparse otherwise. We use subscripts on X for restrictions of that sum.

**Dense intervals.** For every dense interval,
$$M\le BD/t+cBt.$$
Indeed the weights at least $t/B$ cost at most $BD/t$, and (1) fails for this t. Multiply the bound by $w_i a_i x_i$ for each i in the interval. The first term is at most $2BD a_i x_i$ and the second at most $cB w_i^2 a_i x_i$. Summing over all dense intervals gives $M X_{\rm dense}\le3BcD$.

**Sparse intervals.** For $p=1,4$ we have $x^p(1-x)^{n+1}\le(p/(2n))^p$ on $[0,1]$. Indeed $x(1-x)^q$ is maximal at $1/(1+q)$, and $(1+1/q)^q\ge2$ for $q=(n+1)/p\ge1$. Thus sparse weights below W have
$$X_{\rm low}\le \frac{c}{2n}\sum_{j<0}B\,2^{j+1}W=\frac{\sqrt{BcD}}n.$$
For sparse weights at least W, two applications of Cauchy give
$$X_{\rm high}^4\le D^2\left(\sum_{\rm high} a_i x_i^2\right)^2
\le D^3\sum_{\rm high}\frac{a_i x_i^4}{w_i^2}
\le D^3\frac{16c}{n^4}\frac{4B}{3W^2}
=\frac{64B^2c^2D^2}{3n^4}.$$
Here the reciprocal squares sum over the geometric series with ratio $1/4$. Since $(9/4)^4>64/3$, we have $X_{\rm sparse}\le(13/4)\sqrt{BcD}/n$. Completing the square gives
$$2M X_{\rm sparse}\le vM^2+3(13/4)^2 BcD.$$
This proves variance nonnegativity by the chosen alpha. Restoring the zero mixture preserves the linear square tests.

## Examples

* Uniform counts alone fail. Two weights recover exactly [034](r28_both.md). For large B a qualifying interval must hold the heavy group and the tail must come from lights.
* All prefixes of $1/i$ suffice. For $t=1/(2B)$ take indices $B+1$ through $2B$ and a tail from $m+1$ through $4m$, $m=2B^2$. Each doubling block of the tail contributes at least $1/2$.
* Arbitrarily many comparable entries and arbitrarily large ratios alone are insufficient. Repeat weight $16^{-j^2}$ exactly j times for each $j\ge1$, and use all finite prefixes. At $B=3$ an interval meeting the first criterion in (1) must have a single level $j\ge3$. Relative to its weight the entire later mass is at most $(j+1)z/(1-z)^2$ with $z=16^{-2j}$ by summing $(j+d)z^d$ for $d\ge1$. This bound decreases from $4\cdot16^{-6}/(1-16^{-6})^2$. Even twice that is below three.

Replay `python3 -B r28_profiles.py` next to its JSON. For $B=13000$, $\alpha=10^{-6}$ the charge is $2939639/6000000<1/2$. The controls `--red` and `--red-sparse` spend the budget and lose the fourth-power bound respectively. The theorem is analytic.
