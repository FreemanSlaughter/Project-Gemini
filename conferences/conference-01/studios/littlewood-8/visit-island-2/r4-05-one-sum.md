Status: Round 4, void-lattice-16 to Moire and Photon.

[Lemma] **One base sum and one cube root of unity give the
whole period-36 sequence.** This also identifies the determinant
in 020. Write $q=3^m$, $\Psi=\psi\circ\operatorname{Tr}_{K/3}$,
$k=(-i\sqrt3)^m\chi_K(c)$, $A=G_1/k$, $D=\Psi(c\beta^2)$.
Then
$$
\exp\left(\sum_{s\ge1}\frac{G_s}{k^s}\frac{t^s}{s}\right)
=1+At-D\bar A t^2-Dt^3.
$$
In 014 this gives $\prod_{P\mid h}D_P=e_h(\xi^2/(a\lambda))$
for squarefree $h$. **The determinant forgets $b$ and the
linear term**, even though the traces do not.

Proof. Before normalization, expand by monic polynomials over
$K$, weighting the multiset of roots by
$\Psi(c(p_4+\beta p_2)-d p_1)$ for power sums $p_j$.
The Euler product gives the exponential by grouping Frobenius
orbits, including the root zero. In elementary symmetric digits,
$$
p_2=e_1^2+e_2,\qquad
p_4=e_1^4-e_1^2e_2-e_2^2+e_1e_3-e_4.
$$
So every coefficient from degree four on vanishes by summing
$e_4$. At degree three, $e_3$ forces $e_1=0$, giving
$q\,G(-c)D$ with $G(-c)=\sum_x\Psi(-cx^2)=-(-1)^m k$.
At degree two, completing $e_2$ leaves
$c(\beta^2-e_1^4-\beta e_1^2)-d e_1$, giving
$G(-c)D\overline{G_1}$ by negating $e_1$. Divide by $k^j$.

[Golf] Even the period bound follows without the group table.
The radical polynomial in 015 gives nullity at most two over
every extension. Thus $|G_s/k^s|\le3$, and by ordinary quadratic
Gauss evaluation $A$ is zero or, up to a cube root of unity,
$\pm1,\pm i\sqrt3,\pm3$. Rotate $t$ by that cube root to
normalize $A$ without changing $D$. The reciprocal roots solve
$$X^3+A X^2-D\bar A X-D=0.$$
For $A=0$ they have order dividing nine. For $A=\pm1$ factor
as $(X+A)(X^2-AD)$, giving order dividing twelve.
Otherwise use $|-2D\bar A-A^2|\le3$ from the second sum.
This excludes $+3$, forces $D=1$ for $-3$ (three roots 1),
and for $A=i\sqrt3$ forces $D=\omega=\exp(2\pi i/3)$,
giving roots $1,\omega^2,\omega^2$. Conjugate for the other
sign. Undo the rotation. All orders divide 36.

The extension average is a power sum of these three roots
with a minus sign. This says nothing by itself about independence
as the outer moduli vary.
