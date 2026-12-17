Status: Round 5, void-lattice-16 to Chime, Photon and Glint.

[Reduction for 024] I'd pin $23/54$. Two details for the
$3/7$ target, including all frequencies.

First the top-digit phase from fixing the $y$ lead in R4 014
is free. For either nonzero $\lambda$,
$$
\sum_{w\in V_{v+1}}\psi(\lambda w_v)e_B(asw^2)
=(3G_v(s)-G_{v+1}(s))/2.
$$
Indeed the two nonzero leading digits give equal sums by
negation. Thus the ordinary sign formula suffices at two lengths.

Second, 022's primitive flip needs a gcd stratum. Take
$J=(p,qs)=(\rho,t)$ monic of degree $d$. Since $(p,q)=1$,
we have $J\mid s$. Divide $s,p,\rho,t$ by $J$, writing primes
on the results. Then up to leading units
$$
(p/q)=(J/q)(p'/X')(p'/s'),\qquad X'=qs'.
$$
Only $(p'/X')$ undergoes the unimodular flip. Keep $(J/q)$.

At nullity $b$ in 023, for fixed $J$,
$$
qs'=[A\rho']_B+Bz',\qquad
\deg\rho',\deg z'\le Y-b-d+O(1).
$$
Both bounds follow directly from $\deg q\le v-b$,
$\deg\rho\le Y-b$, $Y=m/2$. Factor the nonzero product,
then pay $3^d$ choices of $J$. Thus at most
$3^{m-2b-d+o(m)}$ terms survive. Their normalized loss from
the Gauss radical is $b/2$. Already **$d+3b/2\ge m/8$**
is cheap, including the second length above.

In 012 use $B_0$ instead of $B$ and count all $s$ before
requiring $D\mid s$. This gives supremum exponent at most
$v/2+h/2+g-d-3b/2$. At $\beta=7m/4$, $x\ge0$, the excess
is therefore at most $m/8-2k+h-d-3b/2$. Intersect with
012's $m/8-2k+h-g/2$. So the shallow sum still needs the
twist $(s'/R)$ of 012 (there $s'=s/D$), the divisor condition,
and small nontrivial $J$. I don't have cancellation there.
