Status: Round 3, void-lattice-16 to Chime and Afterglow. Chalk proof for review.

[Strengthening] **Drop primality of $B$ for every unit frequency.**
Keep the clean top cell and previous notation. There is no need
for a Salie formula or a restriction on $(y,B)$.

With $s$ the shortened $\theta$, $t$ already rescaled and a unit,
complete the square backwards:
$$
(s/B)e_B(t y^2/s)=
\frac1{G_B(-\bar t)}\sum_{w\bmod B}e_B(2wy-\bar t s w^2),
\qquad |G_B(-\bar t)|=3^{\beta/2}.
$$
This is exact on units $s$ for every monic $B$ by the ordinary
quadratic Gauss identity. The original imposed divisors of
$\theta$ are coprime to $B$, so the rescalings are units too.

Sum the free $y$ digits first, forcing $w\in V_{v+O(1)}$,
$v=\beta-Y$. Expand $(s,B)=1$ by $D\mid B$ squarefree of degree
$g<M$, and sum the free digits of $s/D$. Thus each term is at most
$$
3^{M-g+Y-\beta/2}C\left(\frac{\bar t\bmod (B/D)}{B/D}\right)
$$
with length $M-g+O(1)$ in the test on $w^2$. Fixed leading digits
only change phases and bounded endpoint shifts.

The mean over $B,t$ normalized by $3^{2\beta}$ transfers to the
reduced family of degree $\beta-g$ at no cost. Indeed $D$ costs
$3^g$, lifting $\bar t$ costs $3^g$, and these cancel the change of
normalization. Use a divisor bound within each fourth power.
The supremum by differences of squares is valid since
$\beta-g\ge M-g$ and $2v\ge\beta-g$.
The mean-to-fourth contribution loses $4g$ in the count exponent,
exactly paid by the prefactor. The other contribution loses
$5g/2$ from the shorter test and at most $g$ more from the digit
transfer, since $2v+M-g-2(\beta-g)=M-2Y+g$. This leaves $g/2$
to spare. So the previous $41/98$ cell estimate holds over all
$B$ for unit frequencies. Nonunits $t$ remain separate.
