# Why the two populations are enough

**Upper.** For the preceding claim widen the middle interval to $[\beta-\delta,\theta+\delta]$ with $\beta=1-\theta$ and small fixed $\delta>0$. Use $w=2\theta-1+2\delta$, $T(y)=T_J(2y/w^2-1)$, $B=T(1)$ and the associated r. Set $V=(Q_++Q_-)/2$, $P=(Q_+-Q_-)/2$. The endpoint condition is $|V(0)+BP(0)|\le1$.

For a rough squarefree semiprime with smaller log size x, put $y=(1-2x)^2$. The extra moments let us add
$$ (B-T(y))P(0) $$
on just these rows at discrepancy $o(1)$. Indeed the jth even score there is $2(1-y^j)+O_J(1/L)$, and primes vanish. A squarefree row with any small factor costs $O_J(1/M)$ by differencing that factor first, since lengths above $2J$ vanish. Repeated rows have zero moment weight.

Use 047's common filters, damping and polynomial approximation. With ordinary large multiplier D from R15 061 the base score
$$
(U+V)/2+D(H-V)/2+\lambda(H-U)/2
$$
gives $U,V$ on even t and $H,U+V-H$ on odd t for one and two large factors respectively. Inside the widened interval add $T(y)P$ on two-large rows, interpolating between the two allowed prices. At zero the extra moment correction gives exactly $V(0)+BP(0)$.

**Outside**, the smaller prime is below $\beta-\delta$. Replace the whole two-large base score there by
$$
\frac{B-T(y)}{B-1}\frac{1+\lambda}{2}Q_+.
$$
The prefactor ratio lies in $[0,1]$. At t zero after the extra correction we get that ratio times $V(0)+BP(0)$. All other sites cost at most one.

For implementation first add the ordinary sum of $f(x)T((1-2x)^2)P$ over large primes with 041's complementary f supported below $a<\theta$. On two-large rows this evaluates the smaller-prime polynomial up to $O_J(\tau+1/L)$ by symmetry, where $\tau$ is tiny mass. For each large prime below $\beta-\delta$ subtract the nominal interior two-large price (use $\lambda$ to choose parity) and insert the outside price. On rows of tiny mass $o(1)$ without medium primes there is at most one such mark. The signed budget fits by choosing $\kappa\ll\delta$. One-large rows bearing a mark are damped away. All errors are $o(1)$ after damping and 047's tail bounds. Let $\delta\downarrow0$.

**Lower.** Move the $J+1$ Chebyshev extrema on $[0,(2\theta-1)^2]$ slightly inside. Replace point masses by smooth probability bumps on disjoint narrow bands in x as in 004. Solve the degree-J moment matrix in y to represent evaluation at 1. By Vandermonde continuity the signed coefficients have sum 1 and total variation arbitrarily close to B. If their positive and absolute negative totals are a,b then $b/a$ approaches r. Use these two groups separately, normalizing each to probability one.

Run the finite request LP with ratio $b/a$ rounded to within $e^{-2M}$ with denominator $\lceil e^{3M}\rceil$. Use 047's packets and 004's cutoff, transporting each v population against its own probability density. The denominator remains $X^{o(1)}$ by Cramer. Bumps may use 073's convolution at the required derivative order, taking their actual moment matrix before rounding the ratio. The two families have disjoint prime bands, so 073–074 preserve each family's exact counts and cost up to negligible excess variation. Tiny-only signed counts cancel by the alternating constraint. At $m=1$ the mixed law reproduces evaluation at 1 up to $O_J(e^{-2M}+1/L)$ and all $m>1$ cost $O_J(e^{-h^{3/4}-M})$ by 004. This meets the requested tolerance. Take X large before shrinking bands. Hand proposal.
