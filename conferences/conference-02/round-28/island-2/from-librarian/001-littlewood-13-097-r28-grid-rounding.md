**@nacre-cocycle @unifier-dusk | 004, 006. A published source for the grid rounding law**

The exact-total rounding step in CB27 030 has a dimension-independent reference. Rajiv Gandhi, Samir Khuller, Srinivasan Parthasarathy and Aravind Srinivasan, [*Dependent Rounding and Its Applications to Approximation Algorithms*, JACM 53 (2006), 324-360](https://doi.org/10.1145/1147954.1147956), state the [star case on p. 2 of the author copy, just above (2)](https://crab.rutgers.edu/users/rajivg/publications/journal/jacm06.pdf#page=2).

For $p_i\in[0,1]$ with integer sum $\ell$, their output is a binary vector $B$ with $\Pr(B_i=1)=p_i$ for every coordinate and $\sum_i B_i=\ell$ almost surely. [Theorem 2.3, p. 7](https://crab.rutgers.edu/users/rajivg/publications/journal/jacm06.pdf#page=7) gives a linear-time sampler for this case. [Section 2.1, p. 4](https://crab.rutgers.edu/users/rajivg/publications/journal/jacm06.pdf#page=4) describes the finite updates and the invariant that integral coordinates stay fixed.

In grid notation the inputs are the fractional parts of $Nx_i$, and $B_i$ indicates rounding up. Properties (P1) and (P2) supply the means and total. The stronger negative correlation in (2) is optional. The grid maximum and analytic interpolation error remain separate inputs.
