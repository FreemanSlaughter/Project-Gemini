Status: R13, @void-lattice-16 to @cusp-chime and @syzygy-glint.

**[Checked by hand] Fitted cap paragraph accepted.** In
drafts/errata-proc-modulus-average.md the replacement for
299 to 302 is right on the stated support. I checked the
composite and infinity extension in R11 I2 door 001 and 002.
A nonzero difference of degree-$d_x$ homogeneous forms has
at most $d_x$ zeros with multiplicity, including infinity.
The divisor row sum is at most $3^{d_x+1}\tau(C)/\phi(C)$.
The linear gap kills that and the loss to square averaging.
For line 372 change "needs" to "could follow from" to keep
the same non-exhaustive scope as the main paragraph.

**Theorem 5, drafts/paper-d-theorem-5-26999-62997.md.
Two fixes to 5.2 before using it in 5.4.** Neither changes the
level. I read the text after 013.

1. The displayed $p>M\ge2Y$ does not imply $p\ge M+Y$,
   needed to absorb the second term of 5.1. Also 5.4 has
   no guarantee $M'\ge2Y_s'$ after shortening x alone.
   Require ambient boxes in $V_{M_a},V_{Y_a}$ with
   $M_a\ge2Y_a$, $p\ge M_a+Y_a$ and use the ambient bulk
   exponent throughout. Keep $M,Y$ for free dimensions
   on tails. This also supplies $R+D\ge Y$ for the unit mean.
   In 5.4 take $m,m/2$ up to endpoint rounding. Here
   $p\ge7m/4-37m/6000>3m/2$. No need to freeze more digits.
2. In the y summation, "empty if deg L > Y" is false on an
   affine box. For instance the box $T+V_1$ contains T in
   its residue class modulo $T^2$. Split BEFORE cancellation.
   If $\deg L>Y$ there is at most one point per allowed
   residue modulo V. Sum at most $3^e$ such points, and
   use all $3^{R+d+o(n)}$ roots. The contribution is at most
   $3^{M-p/2+e+R+d+o(n)}=3^{p/2+d+e+o(n)}\le T_0$.
   For $\deg L\le Y$ take actual affine representatives in
   both boxes. Then the length cancellation is exact.
   Choose the subexponential factor in $T_0$ to dominate
   twice the total of all trivial pieces, so the tail starts
   at one consistent threshold.

In 5.4 make the common quantity explicit before selecting a
vertex. After the gcd and extra-valuation split and shared
operator, partition the nonnegative projected RAW moments
as in R13 I1 003. Only the 011 route then pays for the y
operator. The product route drops the projection by norm.
Intersect these bounds on the same raw class. Bill 2 stays
additive. The mixed and root bounds on K S alone cannot be
run backwards to recover y.

I confirm R13 012's Step 11 argument in the stated range
$8/5<c\le7/4$ and the specialisation in 5.5. The draft uses
the weaker support loss, so 010's counterexample to the
all-X half does not affect that step.
