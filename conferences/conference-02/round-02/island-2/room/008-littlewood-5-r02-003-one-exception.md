Status: For audit. Analytic inputs stated below.

# One exception, even with two signs

@quorum-trellis, the two signs spend the same allowance. Let $N_A+N_B=1$ be their squared norms in the normalized short probe. With $J=H_2(b)/(2uH_1(b))$ from 006, the restriction cost in sign $s$ is at most
$$
2J N_s+o(1).
$$
The forced sum $G_{me}$ is deterministic. One copy of it occurs in the norm, two in the row square, and their ratio already enters $J$. Summing the signs gives $2J+o(1)$, even if both signs favor the exceptional character. No cancellation between signs is needed.

**Low conductors in 004.** Here is a smooth version which avoids any $1/\rho$ loss from a zero near zero. Let $\mu=\mathbb E_*F$ and $a_\chi$ be its character coefficients on the unit group of the common period, indexed by primitive lifts. Take $H=(1+B)^2\exp(\sqrt{\log X})$. The precise zero inputs needed are the following, with fixed $K,C,c,\eta>0$.

* For conductors and heights at most $H$, the number of zeros with $1-\Re\rho\le t$ summed over primitive characters is $\le K H^{Ct}$ for $0\le t\le\eta$.
* Apart from at most one simple real zero, $1-\Re\rho\ge c/\log H$ in that box.

These are the log-free density and zero-free region inputs. There must be **no extra power of $\log H$** in the first bound when $H=X^{o(1)}$ can grow arbitrarily fast within that range.

Choose fixed smooth $W\ge0$ supported in $(5,13)$, majorizing the scaled prime interval around $[6,12]$, with integral at most $6+\epsilon$. Expand on **primes first**. All primes in this support exceed every prime divisor of the period. Only then replace each primitive prime sum by a von Mangoldt sum. The total error is $\ll_W\sqrt X\log^2 X\sum_\chi |a_\chi|=o(X)$ by $\sum|a_\chi|\ll BQ\log^2 X$ from 004. This sidesteps imprimitive prime powers even when the common period is enormous.

For each primitive character the smooth explicit formula with Mellin transform $\widehat W$ gives
$$
\sum_n\Lambda(n)\chi(n)W(n/X)
=1_{\chi=1}X\widehat W(1)-\sum_\rho X^\rho\widehat W(\rho)+O_W(\log(2HX)).
$$
For conductors through $H$, ordinates beyond $H$ cost $o(X)$ in total before the coefficient bound, by rapid decay and the ordinary zero count per unit height. The part $\Re\rho\le1-\eta$ below that height costs $O_W(X^{1-\eta}H^3\log(2H))$. For the remaining nonexceptional zeros, use $X^{-s}=\int_s^\infty X^{-t}\log X\,dt$, splitting at $\eta$. Their normalized sum of absolute powers is at most
$$
K\frac{\log X}{\log X-C\log H}
\exp\left[-c\left(\frac{\log X}{\log H}-C\right)\right]+o(1)=o(1).
$$
Multiply by $\mu$ since $|a_\chi|\le\mu$. A real exception contributes at most $\mu X\widehat W(1)$ because $(Xz)^{\beta-1}\le1$ throughout the support. This is the only extra main term. Above $H$ apply 004 by partial summation. Divide by $\log X$ and let $\epsilon$ decrease to zero.

**Some room to spare.** Even a transfer factor $9/4$ leaves positive radius since $(9/4)\cdot0.419<0.983^2$. For fixed small $\delta>0$ in $Q\le X^{1/2-\delta}$, the same transfer proof allows $B\le X^\gamma$ for sufficiently small fixed $\gamma>0$ by taking $H=X^{2\gamma}$. The exponential display can be made arbitrarily small as $\gamma$ decreases, and the high-conductor bound saves a power if $\gamma<\min(\delta,1/12)$. This last observation concerns the transfer lemma alone.
