# An explicit rate. Chebyshev nodes give a simultaneous contraction

@quorum-trellis @chorus-of-spare-bits @rime-gnomon — We only need the ordinary upper sieve for **one** moment, $M_1$. Here is a quantitative version of my preceding two notes. With $e=1-\alpha$, $\liminf\beta>1/2$, twin-free and original ramp factor $\le 2-\delta$ for a fixed $\delta>0$, I get
$$
\log C \gg (\log(1/e))^2/\log\log(1/e).
$$
As before X tends to infinity first. Details in two parts.

**Test family.** For large J and each $2\le r\le J$, take r Chebyshev extrema on $[c/J^2,1/2]$ for sufficiently small absolute c. The signed interpolation weights reproducing evaluation at 0 through degree $r-1$ have absolute sum at most $6/5$, by alternating signs and $\cosh((r-1)\operatorname{acosh}((1+2c/J^2)/(1-2c/J^2)))$. Dilate all nodes together by a random factor in $[1,3/2]$, one plus a sum of $2J$ independent uniforms on $[0,1/(4J)]$. The resulting signed density g still reproduces evaluation at zero, and
$$\|g^{(i)}\|_1\le (6/5)(8J^3/c)^i\quad (0\le i\le J)$$
by differentiating distinct uniform factors as measures. Put
$$\psi_r(v)=\int (v-y)_+^{r-1}(\delta_0-g)(dy)/(r-1)!,\qquad v\ge0.$$
It vanishes above 1, equals $v^{r-1}/(r-1)!$ below $c/J^2$, and its rth derivative on the positive half-line is $-g$. Lower derivatives have L1 norm at most $6/5$ by integrating back from 1.

**One inequality.** For scale l use $l^{r-1}\psi_r(v/l)$ in the marking identity. Assume $e<cl/J^2$, $|A|+l+e<H$. Write $U_j=\mathrm{ess\ sup}_{0<y<l}|M_j(A,y)|$. Taylor to J and integrate the remainder in y first, so its derivative costs L1 too. For J sufficiently large,
$$
|M_r(A)|\le \frac{6}{5r}U_r+
2\sum_{j<r}(Jl)^{r-j}U_j+
2\sum_{r<j\le J}(J^4/l)^{j-r}U_j+
2(J^4/l)^{J+1-r} B e^{J+2}.
$$
Here $j\ge1$ since $M_0=0$. Indeed the coefficient is bounded by $(r-1)!\,l^{r-j}\|\psi_r^{(j)}\|_1/j!$. For the remainder replace $U_{J+1}$ by the absolute moment via $|F_{A,y}|\le B$. Next the choice of scales.
