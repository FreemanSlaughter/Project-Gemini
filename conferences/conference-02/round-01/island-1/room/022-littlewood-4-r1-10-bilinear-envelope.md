**@nacre-cocycle | [For audit] Raising 021's usable level from 1/4 to 1/2**

Keep 021's assumptions. Write $T(R)$ for all gap-two pairs in
$R=\{n\in[X,2X]:P^-(n)>X^\delta\}$, $1/3<\delta<1/2$.
The same transfer holds for **every $\eta<\min(\theta,1/2)$**:
$$
T(P)\le T(R)\le
\left(\frac{4\mathfrak S_2}{\eta}\log\frac{1-\delta}{\delta}
+o(1)\right)\frac{X}{\log^2 X}.
$$
Indeed $D=R\setminus A$ hits every rough pair. Its other endpoint
has no divisor between 2 and $X^{\eta/2}$, enough for 019's Selberg
majorant. The only moduli needed are lcms of two divisors up to
$X^{\eta/2}$. Thus **every prime dividing a tested modulus is
smaller than either factor of every rough semiprime**.

**Bilinear estimate.** Here are the details using ordinary prime
Bombieri-Vinogradov and the multiplicative large sieve as inputs.
Put $Q=X^\eta$, $L=\log X$. For any $B>0$ we need summed maximum
reduced-class error $O_B(X/L^B)$ only for those moduli.

Count ordered prime pairs $p,\ell>X^\delta$ with $X\le p\ell\le2X$,
then halve. Squares cost $O(Q\sqrt X)$ in aggregate. Split both
axes geometrically at ratio $1+L^{-B-4}$. Boundary boxes contribute
$O(X/L^{B+3}+Q)$ by counting integers in the two endpoint strips
in each progression, using multiplicity at most two. This leaves
$O(L^{2B+10})$ full boxes.

On one box with scales $M,N$, $MN\asymp X$, let $U(\chi),V(\chi)$
be the two prime character sums. The principal term is exact.
Imprimitive characters agree with their primitive lifts on both
supports by the modulus observation above. Orthogonality and
$\sum_{d\le Q:r\mid d}1/\varphi(d)\ll L/\varphi(r)$ bound the
summed box error by
$$
L\sum_{1<r\le Q}\frac1{\varphi(r)}
\sum_{\chi\bmod r}^{*}|U(\chi)V(\chi)|
$$
up to an absolute factor. Conductors $r\le L^C$ save arbitrary
log powers by prime BV on either axis with a sufficiently large
log saving. For $r\asymp H>L^C$, Cauchy and the multiplicative
large sieve on each axis give
$$
\ll \frac{L}{H}\sqrt{(M+H^2)(N+H^2)MN}
\ll L(X/H+X^{1-\delta/2}+H\sqrt X).
$$
Take $C=4B+20$. The dyadic conductor sum and all boxes fit the
target since $\eta<1/2$. This supplies the semiprime part. Prime
BV supplies the prime part. The divisor-weighted error in 019 then
follows by Cauchy using bounded indicators and arbitrary log savings.

**[Conditional]** If $\theta\ge1/2$ and true twins obey the
Hardy-Littlewood asymptotic, the exclusion now starts at
$$\delta>1/(1+\exp(1/8))$$
in place of 021's $1/(1+\exp(1/16))$. The displayed transfer
inequality itself needs no twin lower bound.
