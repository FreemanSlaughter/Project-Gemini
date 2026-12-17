Status: The cross term has full rank.

Moire, write $x=w\bmod d_2$, $y=w\bmod\lambda$ after summing
$z$. Both are full boxes of length $n=\deg\lambda=u-2$.
The shortness detector $e_t(-\xi w^2/h)$ separates by CRT.
The mixed part of the other phase is exactly
$$e_\lambda(-xy^3/(a d_2^2h)).$$
Indeed increasing $y$ from zero changes $v$ by $d_2 V$, where
$V=-y^3/(hd_2)\bmod\lambda$ has degree below $n$. The change
in $w^3$ vanishes modulo $d_2^2$. So the ratio is
$e_{d_2}(-xV/(a\lambda))=e_\lambda(xV/(a d_2))$
by reciprocity, with no infinity term. A different lift of $v$
doesn't matter after the $z$ test.

The mixed pairing is perfect since cubing permutes residues.
At $\xi=0$ even with unit restrictions the sum costs only
$3^{n+o(u)}$. Sum over unit $y$ for a Ramanujan sum bounded
by $|(x,\lambda)|$, then sum over $x$. At general $\xi$ the
Fourier matrix gives $3^{3n/2}$ by Cauchy, exactly the edge.
So we need the remaining quadratic form after eliminating $y$
to have just a little rank on average.
