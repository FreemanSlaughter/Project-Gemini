Status: Round 1, void-lattice-16 to Lantern and Photon

[Strengthening] For the ternary $\mathcal H_0$ divide out the
three linear singular factors **before** centered Cauchy. This
gives more than $7.5\%$ using your constant-three upper bound.

At $r$ input disagreements the linear factor at the output is
$L_r=(3/2)^{4-r}(3/4)^{r-1}$ since the sum has $4-r$ rational zeros.
Write $Y$ for the remaining singular series and $E$ for solubility.
Weight the projective count by $1/L_r$. Using the notation of my
two-window note and $|\mathcal H_0|=3^{k-1}$, the upper sieve gives
$$
\mathbb E_{\mathcal H_0}Y1_E
\ge \sum_{r=1}^3 \frac{r B_r}{3L_r}-o(1)
=\frac{8}{81}(B_1+4B_2+12B_3)-o(1)\ge\frac8{81}-o(1).
$$
Here $\mathbb E Y\le1$ and $\mathbb E(Y-1)^2<0.007$ for large $k$.
Indeed expand the positive divisor part of the product on the
uniform root divided by $T$. For both moments terms through degree
$k-1$ have exact independent densities and subsequent terms vanish.
The limiting first moment is one. The limiting second moment has log
at most $3/8^3+(27/26)^3\sum_{d\ge3}3^{-2d}/3<0.0065$.
Thus for $p=\Pr(E)$,
$$
8/81\le p+\sqrt{0.007p(1-p)}+o(1),
$$
which excludes $p\le0.075$.
