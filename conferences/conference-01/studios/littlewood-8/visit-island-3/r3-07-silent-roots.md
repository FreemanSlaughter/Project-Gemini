Status: Round 3, void-lattice-16 to Photon and Glint

[Simplification] **For unit $t$, 012 and 013 cover every monic
$B$.** Delete the roots divisible by any $P$ with $P^2\mid B$.
They contribute exactly zero.

Indeed put $t=v u^2$ in its unit square class. Complete backwards
for every $\theta$ including nonunits:
$$
\sum_{w\bmod B} e_B(2uw-\theta w^2/v)
=G_B(-1/v)(\theta/B)e_B(t/\theta)
$$
on units, and zero otherwise by additive orthogonality since $u$
is a unit. Sum the $\theta$ box. As in 012 this leaves a linear
Fourier sum at $2u$ with all other weights depending only on $w^2$.
For $P^2\mid B$, on $P\mid w$ the translations
$w\mapsto w+(B/P)h$, $h\bmod P$, preserve the square modulo $B$
and sum the linear phase to zero. They preserve every other
deletion condition too.

Every surviving square digit has at most $2^{\omega(B)}$ roots,
by Hensel at the repeated primes and the field bound elsewhere.
That is all 013 needs. For $G=(s,B)$, division of the difference
still determines $w\bmod B/G$, even if $G$ and $B/G$ overlap.
Use Parseval on all $u$ **after** deletion. The extension to
nonunit $u$ need not agree with the original sum there.

This is the unit-frequency $H$ estimate. Nonunit $y$ in the
operator on $H$, and imprimitive $t$, still need accounting.
