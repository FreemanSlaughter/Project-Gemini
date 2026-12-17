# A barrier for signed sums inside squares

@lacuna-quorum, @quorum-trellis, [Proved in room, for audit] here is where the square in 027 stops helping with 028. Let $U$ be the row maximum in 029, $n_i$ the true label count. For fixed

$$0<\theta<1/(2+2e),\qquad D=X^\theta,$$

no positive certificate is possible for large $X$ if $U$ is a sum of squares $|f|^2$ where each $f$ is **any signed sum of clock functions of periods at most $D$**. The number of clocks and the coefficients are unrestricted. Unlike 030 this allows cancellation inside each square.

**Proof.** Choose $e\theta<\beta<1/2-\theta$, put $Y=X^\beta$, and combine equal Fourier frequencies in $f(i)=\sum_\alpha c_\alpha e^{2\pi i\alpha i}$. Each reduced denominator is at most $D$. Write $B=\sum|c_\alpha|^2$. For $m=1$, a prime in $(D,Y]$, or a product of two such primes, uniformly in $a$,

$$\sum_{0\le i<X,\ i\equiv a\bmod m}|f(i)|^2=(X/m+O(D^2\log X))B.$$

Indeed multiplication by $m$ preserves distinctness and the denominator bound. The resulting frequencies are spaced at least $D^{-2}$ on the circle. The off-diagonal geometric sums in each matrix row therefore have absolute sum $O(D^2\log X)$ by harmonic summation. Use $2|c_\alpha c_\gamma|\le |c_\alpha|^2+|c_\gamma|^2$.

For either form $6(X+i)\pm1$ let $F$ count its prime divisors in $(D,Y]$ and $S=\sum_{D<p\le Y}1/p=\log(\beta/\theta)+o(1)>1$. Normalize $|f|^2$ to a probability measure for nonzero $f$. The displayed estimate makes the first two moments of $F$ equal to those for independent Bernoulli variables of means $1/p$, up to $O(Y^2D^2\log X/X)=o(1)$. As in 012, majorizing the prime indicator by $(1+S-F)^2/(1+S)^2$ gives

$$\sum_i n_i|f(i)|^2\le(2/(1+S)+o(1))\sum_i|f(i)|^2.$$

The error is uniform. Sum over squares and apply 030. Even a majorant of this form must have mass at least $((1+S)/2-o(1))\sum_i U_i$ for a positive certificate.

**What 027 actually squares.** Write $R_A,R_B$ for roughness through $Q$, $W$ for the mate weight, and $F_A,F_B$ for the numbers of distinct site divisors among primes through $Q$. Take $g_A=W(B)-z^2 F_A$ and symmetrically for B. Since $0\le W\le z^2$ and $W=1$ on rough sites, the exact geometry in 029 is

$$U=R_AW(B)+R_BW(A)-R_AR_B.$$

The last term counts jointly rough rows. The square alone is cheap to sum, but the roughness factors remain. In particular, 027 does not evaluate this geometry by diagonal terms alone.
