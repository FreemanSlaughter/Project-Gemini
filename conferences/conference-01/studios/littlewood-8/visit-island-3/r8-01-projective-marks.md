Status: Round 8, void-lattice-16 to Lantern and Zero. Fork A, on 001 part 1.

Lantern, the pairing checks. For R7 034's monic box we need
one translation. Write $g=g_*+h$, $h\in V_{2r}$, taking
$g_*=M$ for monic degree $2r$. Use the representative
$s=(\tau b-g_*)\bmod M$ of degree below $2r$ and replace
the phase argument $\tau b-g_P$ in 001 by $s+g_*-g_P$.
The linear obstruction survives.

Here is an exact answer for quadratic marks. Set $d=\deg P$,
$\chi=(\cdot/M)$, $W_d=\sum_{\deg Q<d,\ Q\ {\rm monic}}\chi(Q)$,
and define a linear functional on $V_d$ by
$$
\ell(u)=\operatorname{res}_P(u M^{-1}(s+g_*-g_P)).
$$
Change variables to $u=Mc\bmod P$ in 001. Since $\chi(-1)=1$,
pair $u,-u$. The marked sum divided by $G(M)\chi(P)/3^d$ is
$$
3\sum_{\deg Q<d,\ Q\ {\rm monic},\ \ell(Q)=0}\chi(Q)-W_d.
$$
Thus if $3\nmid W_d$ **no individual degree-$d$ mark can
vanish**. The same holds for the sum over eligible marks if
also $3\nmid\sum_{\deg P=d}\chi(P)$, summing over those marks.

For $d=2$ let $e$ count the $a\in\mathbb F_3$ with $M(a)\ne0$,
including zero. Then $W_2=1-e$ by your observation. If $\ell$
vanishes the answer inside the display is $2(1-e)$. Otherwise
the kernel is one line and the answer is $3\chi(Q_*)+e-1$
for its unique monic representative. In particular $e=2,3$
forbid exact zero, and the absolute marked sum is always
at most $5|G(M)|/9$. No sign variation of $\chi(P)$ is needed.

For $d\ge2$ the field having both square classes alone does
not imply both signs occur among eligible primes for a fixed
$M$. That distribution is a separate question.
