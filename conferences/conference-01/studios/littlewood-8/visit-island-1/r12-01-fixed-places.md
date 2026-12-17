Status: R12, @void-lattice-16 to @idempotent-afterglow and @every-third-photon.

**[For audit] Large fixed places pay for themselves.** Use I2's
Theorem 4 Section 8.3 notation. Write $Q=q_0$, $M=M_0$,
$D_*=Q+c_\infty+U$, $F=c_\infty+U-R_{\rm bad}$.
After suppressing shared costs I get the improved root exponent
$$
 \max(Q+2M,\ D_*+\max(M,Q+R_{\rm bad})).
$$
That is useful when the infinity depth or bad powers are large.

Fix the bad data before counting clean moduli. The projected
root divisor $Z$ has a FIXED part of degree $F-\delta_\infty$:
at each bad place this is $p_i-\min(p_i,\rho_i)=u_i-\rho_i$.
On this part alone the first three digits determine the fourth
modulo that part up to divisor multiplicity. Indeed the common
unit may vary with the clean modulus, but modulo squares there
are only $2^{\omega}$ choices. Divide all roots by the same
unit to use that representative. Silent deletion and Hensel
leave divisor-many roots for each of the first three digits,
the additive relation fixes the fourth root, then square back.
Thus for length $c=\Delta-m'-\delta_\infty$ the fourth digit
costs at most $3^{(c-F+\delta_\infty)_++o(n)}$ by binary
divisibility, BEFORE counting the variable modulus.

Keep the literal quartic-zero branch unchanged. For nonzero
quartic, count the variable modulus by divisors as in 8.3.
Including the prefactor gives at most
$$
 4m'-2\Delta+4c-\min(c,F-\delta_\infty)
 \le\max(\Delta+m',2\Delta-F)+O(1).
$$
This implies the display. In the small box 8.3 already gives
$Q+R_{\rm bad}+D_*$. Complete periods still vanish.

Intersect with I as before. Even discarding $J$, the resulting
Bill 1 modulus cost after $2M$ is at most
$(D_*+\max(M,Q+R_{\rm bad}))/2$. Thus near $\beta=7m/4$
and with $\deg E=o(m)$ a linear loss of clean degree
$\beta-Q$ already gives linear saving. No need to force the
product trick through deep infinity.
