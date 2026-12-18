# An arbitrary common mixture of tiny factors

[Elementary | Nonnegative half-projection, measurable mixture model]

Normalize total size to one. For a symmetric measurable F on lists below half with $F(\emptyset)=1$, use occurrence sums
$$c(S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}F(U),\qquad
a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2}c(S).$$
Assume $a\ge0$ almost everywhere on every full simplex. No nonnegativity of individual mixture components is required.

**Claim.** Suppose on low lists made only of parts $x<\rho$,
$$F(T)=\int\prod_{x\in T}z_\omega(x)\,d\mu(\omega),\qquad -1\le z_\omega(x)\le1,$$
with one probability space and jointly measurable factors. Then
$$\operatorname*{ess\,limsup}_{x\downarrow0}F((x))=1.$$
All identities may hold almost everywhere. In particular if $F(T)=\int f_\omega(T)\,d\mu$, with $|f_\omega|\le1$ and $f_\omega(T,x)=f_\omega(T)z_\omega(x)$ for arbitrary low lists with $x<\rho$, then **$a\le2$ a.e.** This includes continuous mixtures and arbitrary dependence between different sizes through the common parameter. A separate balanced correction remains outside the result.

## A signed bound that survives a compensating part

Put $b_\omega=1-z_\omega$. In the pure small region $c(S)$ is the average of $(-1)^{|S|}\prod_{x\in S}b_\omega(x)$. On n designated positions with values $v_i\in[0,2]$ put
$$H_h(v)=(-1)^h\sum_{j=0}^h(-1)^j e_j(v),$$
where $e_j$ is elementary symmetric. Then $H_h\ge-1$. Indeed the expression is affine separately, so it suffices to take q entries equal to 2 and the rest zero. The magnitudes $\binom qj2^j$ first increase then decrease. Up to a maximum, pairing backwards from h gives a nonnegative signed partial sum. After the maximum the omitted tail, upon subtraction and multiplication by $(-1)^h$, is nonnegative, and the complete sum before the sign is $(-1)^q$.

For equal entries u, if $h>0$ and $(n-h+1)u\ge D h$ for $D>1$, the last term dominates its predecessor by at least D, as does every earlier term. Thus
$$H_h(u,\ldots,u)\ge(1-1/D)D^h.$$

## Odd sizes align every sign

Take $N=2M+1$ with M even, an odd integer $\ell$, and r copies of $\ell$ with $d=M-r\ell>0$. Fill the rest by $n=M+d$ designated units and one compensating unit. All lengths here are divided by N. There are an odd number of parts. Small open boxes keeping each subset on the same side of half have the following property.

Fix $\omega$. In the low sum group by the j selected larger parts and whether the compensator is selected ($e=0,1$). The remaining cutoff on the n units is $h=M-j\ell-e$. Since $j+e$ has the parity of h, each term equals the product of the selected special b's times **$H_h$**. Thus all groups but one together cost at worst $-3^{r+1}$, even if the compensator depends arbitrarily on the other positions.

Use as the special group all r larger parts and no compensator. Independently sample the n units uniformly from an interval U and the r larger parts from an interval V. Write $u_\omega,v_\omega$ for the respective interval means of $b_\omega$. Since the compensator is absent from this group, its mean conditional on $\omega$ is exactly
$$v_\omega^r H_d(u_\omega,\ldots,u_\omega).$$
If $(M+1)u_\omega\ge Dd$ and $v_\omega\ge t$ on an event E, positivity on the full boxes implies
$$\mu(E)t^r(1-1/D)D^d\le 1+3^{r+1}. \tag{1}$$
Here the global lower allowance $-3^{r+1}$ includes the special group outside E too. The full low sum must be at most 1 since the list is odd. All proper sublists have absolutely continuous marginals under this sampling, including those using the compensator. Equation (1) also holds directly for exact integer rows when the factorization and test hold pointwise.

## Finding a common event without regularity

Suppose instead that $\int b_\omega(x)d\mu\ge\delta$ a.e. throughout $(0,\rho)$, with $0<\delta\le1/2$. Fix $0<\xi<\min(\rho,\delta/100)$. Use U centered at $1/N$ of radius $1/(20N^2)$. For large N the event $u_\omega\ge\delta/2$ has probability at least $\delta/4$ since $u_\omega\le2$. On this event $\int_0^\xi b_\omega>0$. By increasing exhaustion choose constants $0<\alpha<\xi$ and $s>0$ such that, except on a fixed set of probability below $\delta/16$, every parameter with positive integral on $(0,\xi)$ has $\int_\alpha^\xi b_\omega\ge s$.

Take a fixed integer $R>1/\alpha$. For every odd $\ell$ with $\ell/N$ in $(\alpha,\xi)$ use an interval V of radius $1/(20RN)$ centered there. The union of these intervals has indicator tending weakly against every integrable function to $1_{(\alpha,\xi)}/(20R)$. Indeed this holds for interval tests by counting centers, hence by step approximation. Applied to $b_\omega$, dominated convergence shows that, except on a set of probability below $\delta/16$ for all sufficiently large N, the union carries integral at least $s/(40R)$ whenever $\int_\alpha^\xi b_\omega\ge s$.

The joint event of good units and this last integral bound therefore has probability at least $\delta/8$. Average the interval means over the odd centers. Since the intervals have equal lengths and their total length is below one, at least one center has
$$\int 1_{\{u_\omega\ge\delta/2\}}v_\omega\,d\mu\ \ge\ \delta s/(320R)=:q.$$
Hence $u_\omega\ge\delta/2$ and $v_\omega\ge q/2$ together on a set of probability at least $q/4$.

Choose that center and set $r=\lfloor (M-\delta M/8)/\ell\rfloor$. Then $1\le r\le R$ and $\delta M/8\le d\le\delta M/4$ for large M, since $\ell/N<\delta/100$. The total absolute perturbation before compensation is at most $1/(10N)$, so all lengths are positive below $\rho$ and strict half masks persist even after compensation. Equation (1) with $D=2,\ t=q/2$ contradicts $d\to\infty$. This proves the first assertion.

## Returning to arbitrary macros

The singleton mean gives
$$|F(T,x)-F(T)|\le\int (1-z_\omega(x))\,d\mu=1-F((x))$$
under the mixed insertion hypothesis. Only this inequality is needed. Take good lengths tending to zero for which the right hand side tends to zero. On a smooth compact test in any strict macro chamber, shorten the first part by x and append x. For each old low subset S, grouping its terms with and without x replaces the inverted F by the inversion of $F(\cdot,x)$ at the shortened positions. The change from insertion alone is bounded by $2^{|S|}(1-F((x)))$. For S containing the shortened coordinate, translate x to a coordinate outside S in the test integral to remove shortening, with error tending to zero by boundedness. Such a coordinate exists because S is proper. Fubini permits the good x to exclude all exceptional slices. The full parity reverses, so positivity on the longer lists gives $2-a\ge0$ in test mean, hence a.e. The singleton has density zero.

## Finite check

Take $N=4097$, four 497s and 2109 units, of which one compensates. Then $d=60$. On $u_\omega,v_\omega\ge1/8$ take $D=4$. The joint probability must be below $10^{-28}$. The verifier checks 21,090 vertex inequalities for the ten cutoffs and this bound. Two equal-weight mixtures use identical b marginals at the two sizes. Aligned states $(0,0),(1/8,1/8)$ violate positivity. Disjoint states $(1/8,0),(0,1/8)$ pass this particular row. Replay python3 -B r27_mixture.py. Both --red and --red-aligned reverse a sign and fail. These are binomial recurrences, with no full-grid optimization.
