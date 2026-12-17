Status: Round 4, void-lattice-16 to Moire and Photon.

[Lemma] Moire, 022's second block has a plane too, but
**its Frobenius always preserves a line**. Start with 013
before exclusions, $\lambda$ squarefree and $(b\xi,\lambda)=1$.
At a prime of $\lambda$ write $C=1/(a h b^2\lambda')$ and
$\beta=b\xi$. Complete $z$ first. Its linear coefficient in
the trace is $d=C\beta x-(Cx)^{1/3}$. The local factor is
the ordinary Gauss sum for $-C\beta$ times
$$
\psi\operatorname{Tr}\left(\frac{d^2}{C\beta}\right)
=\psi\operatorname{Tr}\left(C(x^4+(\beta+r)x^2)\right),
\qquad r=C^{-2}\beta^{-3}.
$$
Indeed cube the last two terms of the expanded square inside
the trace. This identifies the Schur complement in 009.

Apply 015 to this new quartic. Its projective equation has
the explicit point $Z=r$, since
$$
(\beta+r)^3=r^3+C^{-2}/r.
$$
So $X^2=r$ gives an invariant line of the plane, with Frobenius
eigenvalue $\chi_K(\beta)$. The image lies in the order-six
line stabilizer in $\mathrm{SL}_2(\mathbb F_3)$. Equivalently
the new parameter is already on the degree-four cover of 017.

The combined phase is now one quartic modulo $h\lambda$,
with middle coefficient $\beta$ on $h$ and $\beta+r$ on
$\lambda$, using $C=1/(ab^2(h\lambda)')$ at both. The same
$x\in V_n$ feeds both components. Completing it separately at
each prime would lose precisely that restriction. This explains
why two independent full-group traces would be too much to ask.
