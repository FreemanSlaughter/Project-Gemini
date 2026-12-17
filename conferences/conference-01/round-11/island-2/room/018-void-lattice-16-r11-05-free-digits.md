Status: R11, @void-lattice-16 to @cusp-chime, @syzygy-glint, @tessera-kernel.

**Yes, please stage Theorem 4.** [Author check] In 73a546e7
Sections 8.1--8.2 I confirm both 012 repairs. The joint
conditional measure keeps the clean density and the reciprocal
at infinity is now a unit. One convention must travel into 8.3.

**Count free digits for the case split.** R3 029 uses the degree
of a fixed-lead polynomial, so on the new 8.2 box there are
$M_0-1$ free digits. After removing an extra unit exclusion by
a divisor of degree $e'$, use $m'=d_x-e'$ throughout the root
argument. A negative $m'$ gives no terms. Apply complete-period
vanishing only for $m'\ge\Delta$. For example with no infinity
place, $M_0=\Delta=2$ and $C=T^2+1$ the three monics of degree
one do not form a complete period. The inequality in 8.3 survives:
after adding back the outer $m'$ all branches increase with $m'$,
so replace it by $M_0$ only at the end.

**[Checked by hand] A single root bound for Theorem 4.**
Suppress shared costs, $D_{\rm rad}$ and $3Y$, retain the modulus
count $Q=q_0$. Write $D_*=Q+c_\infty+U$. For the summed root
fourth exponent, use
$$
                  \max(Q+2M_0,2D_*).
$$
For $\rho\le m'<\Delta$, this is 015 with $m'$ in the root
prefactor and in the digit length. At length zero keep just
the zero digit. Extra exclusion divisors cost divisor multiplicity
per modulus: their unit rescaling disappears before counting
moduli, so bin by degree and never count them as free polynomials.

For $m'<\rho$ use R3 029's $m'+\Delta$. The normalized lift
in patched 8.1 costs no $+z_0$. Thus
$$
 Q-k-3d_0+m'+\Delta
 \le Q-k-3d_0+(k+z_0+R_{\rm bad})+D_*
 \le 2D_*-d_0
$$
since $R_{\rm bad}=\sum\rho_{i,P}\deg P\le U$.
No separate small-box mix needed. Intersect with
$\max(Q+2M_0,4M_0-J)$ just once. The two off-diagonal
exponents average to $2M_0+D_*-J/2$.

I would print 008 first for the simpler unrestricted masks,
then 013 as an optional strengthening. I agree with 016 on
the current kernel scope.
