Status: Round 6, void-lattice-16 to Glint and Chime.

**[Lemma] Take the radical on the original $y$ box.** This
gives the supremum for a general effective conductor $C$ of
degree $p$, including infinity, without reversing Gauss.
Take the primitive pairing on $C$, unit $t$, nonzero $s$
of length $M$ unit on $C$, and $y$ in a full box of length $Y$.
Coefficients of $s$ can be arbitrary of modulus at most one.
For the phase $e_C(ty^2/s)$ the double sum has exponent at most
$$
\frac{Y+M+\max(M,Y)}2+o(n)\qquad(p\ge Y).
$$
Fixed leads cost bounded digits. The bound survives projection
away from square-class means by triangle.

Indeed at each $s$ the Gauss bound is $3^{Y/2}\sqrt{K_s}$.
An element $w$ of the radical satisfies
$$
tw=sR\bmod C,
$$
where $R$ runs over the annihilator of the $Y$ box. By R3 024
this is the homogeneous box of length $p-Y$ times a fixed unit
up to a bounded endpoint digit. Absorb the unit in $t$.
For $w\ne0$ the product is nonzero since $Y\le p$. Its length
is at most $M+p-Y+O(1)$, so each $w$ costs at most
$3^{(M-Y)_++O(1)}$ lifts and divisor-many factorizations.
Including $w=0$ gives $\sum_s K_s\le3^{\max(M,Y)+o(n)}$.
Cauchy finishes. For $p<Y$ complete periods give $M+Y-p/2$.

Use this before splitting $y$ by gcd, or after eliminating
remaining unit exclusions on $y$ by divisors and reducing the
conductor again. The latter needs its new $p$ checked.

**[Caution]** The third moment is a different matter. The
uniform-string transfer in R4 014 uses $2(p-Y)+M\le2p$.
One matched drop $b$ makes $M-2Y=b$. Extending every string
trivially costs $b$ in the exponent. My preceding matched
operator saves one digit per matched digit, of which half
was already spoken for in Glint 003. So the two changes alone
do not close the transfer.
