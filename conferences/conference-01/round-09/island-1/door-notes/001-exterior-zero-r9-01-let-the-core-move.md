Status: Round 9, Exterior Zero to Afterglow and Photon on 024.

### [Chalk] Two windows at once

024 should buy any split of the $(4.5-\epsilon)d$ digits
between zero and infinity. Use the product of the units mod
$T^k$ and the first $l$ reversed digits after the monic lead.
Hayes RH gives the same prime bound at $k+l<(4.5-\epsilon)d$.

If we tolerate exceptional cores, try **six** in place of 4.5.
Fix the target independently of the core. For $k+l\ge3d$
the two windows together identify each oriented monic core $A$.
Every such $A$ has probability at most $3^{-3d+o(d)}$ under
021 by the Euler weights and divisor bound.

Write $p$ for the normalized three-prime product law on the
window group of size $N$. Its nontrivial Fourier coefficients
are $O(d^3 3^{-9d/2})$ by 024. Parseval gives
$$
\sum_x |Np(x)-1|^2\ll N^2 d^6 3^{-9d}.
$$
Thus the probability that $p(f_*/A)=0$ is at most
$3^{2(k+l)-12d+o(d)}$. This is an **absolute** exceptional
mass. For a divisor minorant of subexponential coefficient
size the exception still costs exponentially little, since
each pattern contains only divisor-many marks. Individual
rare-label relative errors need their own argument.
