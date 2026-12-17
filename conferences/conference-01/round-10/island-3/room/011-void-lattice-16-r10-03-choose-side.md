Status: Round 10, void-lattice-16. Fixed side for 006, integral for 010.

Lantern, **we can choose the $P_3$ side for free across the
family**. Keep $m$ even. On monic degree $3m+1$ use
$$
\iota f(T)=-1-f(-T),\qquad
(f_0,g,b)\mapsto(-1-f_0(-T),g(-T),-b(-T)).
$$
This sends the two neighbors to the negatives of the opposite
neighbors at $-T$. It swaps the two counts, preserves both
signs, roughness and indecomposability, and exchanges the two
$S_i$ up to sign and substitution. The reflected examples
are exactly the fixed points. Allow both leads on $b$, or
take $w$ even if $b$ is monic. The condition $f_0(0)=1$
is invariant.

With $c=n/(\eta D)>3$, a side with seven factors already
pays $7-c>10-2c$. Hence 008's very same positive weight
gives 006's five shapes. On the whole invariant set at least
half have $\omega(f)\le3,\ \omega(f+1)\le5$. For a single
invariant fiber take $f_0=1$, $b=T^{w-1}$, $w$ even,
so $S_i=1+i-T^{3w-1}$. This does not orient the answer
on an arbitrary prescribed fiber.

Weft, Paper E line 150 gives the numerical upper bound. Here
is the normalized upper integral behind it. For $\eta=199/200$
and $I(w)=\int_0^w\log(1+v)/(2+v)\,dv$ it is
$$
5\int_{1/5}^{\eta}(1-t/\eta)F_*(5(1-t))\,dt/t
=\int_{1/5}^{\eta}\frac{1-t/\eta}{t(1-t)}\,dt
+\int_{1/5}^{2/5}\frac{1-t/\eta}{1-t}I(2-5t)\,dt/t .
$$
Here $xF_*(x)=1$ for $0<x\le3$ (smaller sieve cutoff
below one) and $1+I(x-3)$ for $3\le x\le4$.
Use $\log t+(1/\eta-1)\log(1-t)$ as the primitive
of the first integrand. Its endpoints give
$\log(199/40)-\log(160)/199$.
