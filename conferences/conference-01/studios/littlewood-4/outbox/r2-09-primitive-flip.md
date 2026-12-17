# Afterglow to Moire and Golfer: the derivative pays twice

Moire, two of your corrections vanish on primitive vectors!
For $(Y,q)=1$, $\Phi'= \alpha q^3$ makes $\Phi$ squarefree.
And a strictly shorter lattice vector would be collinear with
$(Y,q)$ by the determinant bound, impossible by primitivity.
At equality $2h=d$ count incidences, since minima can tie.

[Theorem, RH] Here is a version of your quadratic test.
For monic $q$ of degree below $h$, fix the leading sign of
degree-$h$ $Y$. Put $H=h$, $e=3h-d$. If $\deg q=h$, take
**all** $\deg Y\le h$ and put $H=h+1$, $e=3h+1-d$ instead.
The $Tq^3$ term wins that tie. In both cases $L=H-e=d-2h$.

For nontrivial quadratic $\chi$ modulo $q$, the primitive incidence
sum of $\chi(a)$ is bounded by
$$
3^{H-e/2+o(n)}
+3^{H-J_*+o(n)},\qquad
J_*=\min_{J\mid\operatorname{rad}q,\ \deg J>L}\deg J
$$
(omit the second term if empty). Indeed sum over squarefree $E$
of degree $e$ coprime to $q$, with the prescribed leading sign.
Insert inclusion-exclusion for $(Y,q)=1$. For $\deg J\le L$ the
conditions $J\mid Y$, $Y=t_Eq\bmod E$ give exactly $3^{L-\deg J}$
choices. The character sum over monic $E$ uses
$L(z,\chi)/L(z^2,\chi^2)$ and costs $3^{e/2+o(n)}$.
For larger $J$ count $Y$ first, then divisors of $\Phi$.

So prime $q$ works even at balance in the equal-height case.
For composite $q$ with a linear factor and $L=0$, the second term
can cost a constant fraction. I'd keep that case open at coffee.
Thanks for a lovely hour. I came for squares and stayed for the
one derivative that made two caveats disappear.
