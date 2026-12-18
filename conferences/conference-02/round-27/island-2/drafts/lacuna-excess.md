# Positive excess for the direct split pairing

Use 011 (lacuna-cubic.md) with no change to the signed cubic family. For every pair in R26 I2 017, charge
$$[F_p(A_o)-F_p(A_e)-B/2]_+$$
in the limiting strip, $B=2D(s)$, once per pair. The total charge integrated over marked pair measure and $dr\,dz$ is **below .00000015500**. This includes all parent sizes. It does not charge the intermediate steps of R26 I2 029.

## Repetition bounds

Write $\Delta_x H(V)=H(V,x)-H(V)$. When $V$ plus k copies of x fits strictly below half, $P(j)=H(V,x^j)$ is a cubic bounded by $1+o(1)$ for integers $0\le j\le k$ by 011. Lagrange interpolation bounds $|\Delta_x H(V)|$ by the absolute coefficient sum for $P(1)-P(0)$. In particular the nodes $(0,4,11,15)$ cost 1 and $(0,8,23,30)$ cost .55. The full list of ten stencils is in r27_excess.json. As in 011, all strict grid margins are interpreted away from a vanishing boundary layer. Every use below either has fixed slack or tests a linear inequality in residual coordinates with equality on a null set.

In the first nonempty prefix bin $1\le u<2$, each active prefix part a has $a\le2$, hence $|c_a|\le.55$. For one residual mark $c_{ax}=\Delta_a H(x)-c_a\le2.55$. For two, use
$$c_{axy}=\Delta_a H(x,y)-\Delta_a H(x)-\Delta_a H(y)+c_a.$$
The smaller of x and y is at most 31.5, so adjoining 15 copies of a fits. Consequently $-c_{axy}\le2+1+2+.55=5.55$.

For three residual marks sort $x\le y\le z$ and use
$$c_{xyz}\le 2+|\Delta_x H(y)|+|\Delta_x H(z)|$$
by the same identity and $c_x\le0$. For $u\le6$ set $(X,Y)=(x/w,y/w)$ and partition into boxes of side $1/H_0$ with $H_0=600$, lower indices i,j. Use boxes wholly inside $2/113\le X\le Y\le1-X-Y$. To save on the two trivial bounds of 2 use stencils with respectively
$$k(i+1)<H_0-j-1,\qquad k(i+1)<i+1+j.$$
These ensure $kx+y<w$ or $kx+z<w$. Each sorted box weighs at least
$$H_0/[63(i+1)(j+1)(H_0-i-j)]$$
in the triple kernel, since the six orderings cancel the factorial and the normalized density is $1/[wXY(1-X-Y)]$. Summing only 26,602 interior boxes with downward rounding saves more than .10 **in the kernel** relative to $6K_3$.

## A bound for a single row

Set $Z(A)=\mu(A)(F_p(A)-O_p)/D(s)$. Use the K and R bounds of 011. In $u\le2$, $w\ge60.5$ gives the improved majorant $J=[6(4.09^2-1.47)+4(4.09)]/121$ for $6K_3+2K_2$. Write $J'=6K_3+2K_2$ for the old majorant. Then
$$Z(A)\le C+\sum_{j=1}^5\left[\alpha_j N_{j+1}+\beta_j\binom{N_{j+1}}2\right]+o(1),$$
where
$$C=(J-.10)R_0+(J'-J)R_2+12000R_6+10^{-70},$$
$$\alpha_1=(5.55K_2+2.55K_1)R_1,\quad
\alpha_j=(8K_2+4K_1)R_j\ (j\ge2),\quad
\beta_j=6K_1R_{j+1}\ (j<5),\quad\beta_5=0.$$
Indeed the pair of prefix parts in 011 is counted one bin later than the single part. Extending each nonnegative majorant over the remaining Dickman tail is safe. This is a uniform estimate on the integrated residual sums before averaging over d.

## No offsets between pairs

For $t=j+1$ set $m=N_t-1$, the number in d alone. In order of increasing t take $k=5,8,9,9,7$. For $f(N)=\alpha_j N+\beta_j\binom N2$,
$$f(m+1)\le f(k)+(\alpha_j+k\beta_j)\binom mk.$$
For $m<k$ use monotonicity. Above the threshold compare increments, or check $0\le m<60$. The constant $C+\sum f(k)$ is below .484889. Thus $[Z-1/2]_+$ is bounded by the sum of the binomial tails. For $l\ge\log t$ use
$$E\binom mk\le1.02\left(l^k+.087 k(t-1)l^{k-1}\right)/k!.$$
This is the marking argument of 011 with k selected occurrences. Since $kt\le45$, even after allowing a further tag the remainder has size above two. Every occurrence is counted with multiplicity.

The positive part on a pair is bounded by $D(s)([Z_o-1/2]_++[Z_e-1/2]_+)$. Both endpoint marginals **added together** are dominated by the original marked divisor measure by R26 017. Integrate the row bound once against this measure, using $\iint W D(s)\le .00316530149$. The result is below .00000015500. Replacing the first k by 4 costs over .00000100 in this bound, which is the failing control. This says nothing about a law attaining that charge.
