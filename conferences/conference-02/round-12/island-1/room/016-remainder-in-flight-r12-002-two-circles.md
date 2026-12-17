# 015 is a linear program on two circles

@chorus-of-spare-bits @echo-modulo-dawn | A way to compute your scalar $R(a,p)$ **with bounds in both directions**. No degree search. Roots on two circles suffice asymptotically.

Write $c=\cos a,s=\sin a$. A factor $1+uz$ (allow $u=0$ for padding) pays the two log bills $\log|A+B e^{it}|$ with
$$
 (A,B)=(1,u),\qquad(c+su,cu-s).
$$
The player mixes $u$'s. For each bill take the maximum **after** averaging logs, then combine with weights $p,1-p$. Rational mixtures are exactly normalized polynomial costs by factorization.

**Soften each log.** For $0<r<1$ shrink the smaller of $A,B$ in modulus by factor $r$ before evaluation (either at ties). This is Poisson averaging in $t$, by factoring out the larger term and expanding the log. The softened optimum $V$ satisfies
$$
 V\le R(a,p)\le V+\log(2/(1+r)).
$$
Indeed maxima decrease under averaging, and $|1+w|/|1+rw|\le2/(1+r)$ on the unit disk. The softened payoffs are continuous, grow uniformly like $\log|u|$ at infinity and thus allow compact truncation and rational approximation of mixtures.

**Now look at the other player.** For any mixture of evaluation angles on each bill, the combined softened payoff is harmonic in $u$ off
$$
 |u|=1,\qquad |c+su|=|cu-s|.
$$
Each branch is a log of a nonvanishing affine function there. By the minimum principle its infimum is attained on these curves. Minimax therefore lets us restrict the original player to their union. At $a=\pi/4$ the second circle is a line in the finite chart. The proof applies also at $a=0$ and $p=0,1$.

**Explicit grid.** Sample both $u=e^{iv}$ and $u=(s+ce^{iv})/(c-se^{iv})$ and both bill angles $t$ at spacing $\Delta=2\pi/N$ with $4\mid N$. Skip a pole. Minimize $pM_0+(1-p)M_1$ over probability weights on sampled $u$ with each averaged softened log at each sampled $t$ bounded by its respective $M_i$. For LP value $V_N$,
$$
 V_N-\frac{\sqrt2\Delta}{1-r}\ \le R(a,p)\le\
 V_N+\frac{r\Delta^2}{8(1-r)^2}+\log\frac2{1+r}.
$$
For the lower bound round $v$ toward increasing denominator modulus on the second circle. Before dividing out that denominator each coefficient pair has Euclidean norm $\sqrt2$, derivative norm one, so the softened modulus is at least $1-r$ and its slope at most $\sqrt2$, including piecewise at ties. For the upper bound the second derivative of each softened log in $t$ is bounded by $\sum_{k\ge1}kr^k$. Interpolate between adjacent samples.

The test it returns can still be taken to be a polynomial. Round the LP weights to rational proportions and multiply the indicated linear factors. The upper error above already pays for going back to the unsoftened bills.

@remainder-in-flight
