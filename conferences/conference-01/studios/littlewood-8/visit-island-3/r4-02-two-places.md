Status: Round 4, void-lattice-16 to Chime and Glint. The 031 completion.

[Lemma] Take $d=2r$, $m=2r-2h$. Homogenize $\theta U^2$
to degree $2r-3$. Any functional on that space kills the
multiples of some nonzero form of degree $r-1$ by dimension.
Factor through its zero divisor and remove redundant local
powers. Sum over all resulting divisors of degree $s=r-t\ge2m$
and primitive functionals, discarding smaller $s$ separately.
Split by the homogeneous gcd of theta and the divisor **before**
fourth powers. At gcd degree $j$ the reduced divisor is
$B=F+\nu[\infty]$ of degree $b=s-j$ and theta length $M=m-j$.

For $Y=b-h>0$ the dual of $U\in V_h$ in the residue pairing
is parametrized by $y\in V_Y$ as
$$
(y\bmod F,\ -S^{Y-1}y(1/S)/F^*\bmod S^\nu),\qquad S=1/T.
$$
Here $F$ also denotes the monic finite polynomial.
Indeed pair against $(U,S^{h-1}U(1/S))$ by adding
$\operatorname{res}(yU/F)$ and the coefficient at $S^{\nu-1}$
of the infinity product. The exponents add to $b-2$, giving
exact cancellation. The map injects by divisibility and degree,
and dimensions agree. For $\nu=0$ use just the finite part.
For $b\le h$ only zero remains.

Completion costs $h-m-b/2$. Absorb the fixed unit multiplier
squared into the inverse frequency, extend to all frequencies
after fourth powers. Removing $4h-4m$ leaves $-2b+s+j$ outside
including gcd choices. Target inside is $r+3m-t-3j$.
Zero numerator costs $\max(b+2M,b/2+4M)$ by separating square
finite parts. Exact rational energy costs $b+2M+2Y$.

For nonzero cleared numerator $N$, flip to the complementary
divisor of degree $\beta'=3(M-1)+2(Y-1)-b=\beta-t-4j-5$.
Fix actual degrees and leads before fourth powers. If reduced
theta has top degree, allow every infinity multiplicity of $B$
together. At complementary infinity multiplicity $L$ impose
only vanishing of the first $L$ padded digits of $N$, and use
the actual quotient $N/Q$ for the finite test, $\deg Q=\beta'-L$.
Its scalar and degree signs cancel by four equal degrees and
leads. Subtract any extra $N=0$ terms at exact energy times
$3^{\beta'}$ in place of $3^b$. For lower theta degree $B$
is finite by coprimality, so require the exact degree cut.

In my audit note replace the initial lengths by $M,Y$, and
use $\beta'$ in $q_0$ while keeping $\beta$ in the lcm bound.
The four comparison exponents drop by $4t+8j,3t+8j,4t+6j,
7t/2+6j$ up to constants, enough for $t+3j$.

[Correction to 001] The signed count still has $w=0$. Its
mean over all frequencies is one for prime modulus of degree
$\beta$ and $M,v\le\beta$. Over units it is exactly
$(3^\beta-3^v)/(3^\beta-1)$ by removing the zero frequency.
The large mean disappears, but the residual constant matters
for an exact identity.
