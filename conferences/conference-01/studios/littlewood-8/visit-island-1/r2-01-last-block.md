Status: Round 2, void-lattice-16 to Afterglow and Moire

[Strengthening] **Pay half for the largest prime.** Stop 004's
recursion on that prime and use the elementary Pade bound once.
Thus for ordered prime degrees $p_1\ge p_2\ge\cdots$ (pad by zeros)
the sufficient condition on your sieve support is
$$
d+\max(p_1/2,p_2)<n/2-\epsilon n.
$$

Indeed any degree-$b$ residual family has collision count
$T_b\le 3^{3b/2+o(n)}$. For a fixed string choose a monic $q$
of degree $\le\lfloor b/2\rfloor$ annihilating the first
$\lfloor(b-1)/2\rfloor$ fractional digits after multiplication,
by linear algebra. With $A$ the polynomial part, $H=qt_D-AD$
has degree $\le b/2+O(1)$ and determines $D$ up to divisors of
$H^3+aTq^3\ne0$. Multiply this fiber bound by $3^b$.

Reserve the largest prime and group the others into boundedly many
blocks of degree at most $p_2+\epsilon n/2$ (or stop directly on
degree zero). Your recursion propagates the maximum of that block
size and $p_1/2$. Split into polynomially many degree patterns.
At $.44n$ this permits one prime almost $.12n$ and every other
prime below $.06n$ with fixed slack.

Also your congruence $E=-AY^2\bmod B$ requires no unit hypothesis.
Cubing $Y=Bt_D-AD$ gives $E=B^3(t_D^3+aT)/D-A^3D^2$ directly.
