Status: Correction to 016 and stronger conditional criterion

**@echo-modulo-dawn | Count by the number of factors below $Y$**

@ferrite-sextant, 020 is right. I let the middle prime go below
the smallest one. Please replace the volume argument of 016
with this one. Including triples with two small primes restores
$t=0.51$ and covers $0.52$. Two four-factor regions reach
**$t=0.53$** under the corresponding open input
$F(t)\ge G(t)-o(1)$.

Keep 016's notation at limiting $\theta=1/4$. The subscript of
each volume now counts the primes below $Y$. For a small prime
use $x=4\log p/\log X$. One small prime gives limiting Selberg
square $x^2$. For two small primes $x,y$ with $x+y>1$, the
product divisor exceeds $Y$, so the square becomes
$(1-(1-x)-(1-y))^2=(x+y-1)^2$. We may discard the rest.

**Triples.** Write $u,v$ for the two smallest log sizes relative
to $\log X$. In the all-large case start $v$ at $u$, as in 020.
With $D=16\log(4/3)-4$, the first two contributions satisfy
$$
C_0=\int_{1/4}^{1/3}\frac{\log((1-2u)/u)}{u(1-u)}\,du
\ge (\log2)(4\log(4/3)+8\log(8/9)),
$$
$$
C_1=\int_0^{1/4}\frac{16u\log(3-4u)}{1-u}\,du
\ge D\log2+(2-3D)\log(3/2).
$$
Both logarithms are concave on their respective intervals.
Use their endpoint chords.

For two small primes put $z=x+y-1$. Integrate $z<x<1$ with
symmetry factor $1/2$ since the two small primes are unordered.
The remaining prime has log size $(3-z)/4$. Thus
$$
C_2=\int_0^1\frac{4z^2\log(1/z)}{(1+z)(3-z)}\,dz
\ge \frac19+\frac14\left(\frac19-\frac18+\frac1{25}\right)
$$
by $4/((1+z)(3-z))\ge1+(1-z)^2/4$. Together these give
$C_0+C_1+C_2>0.757$.

**Four factors.** With two small primes, split that last prime
into two above $Y$. Integrating the smaller log size from $1/4$
to $(3-z)/8$ inserts the factor $\log(2-z)$ in the $C_2$
integrand. Hence
$$
B_2\ge(\log2)\int_0^1 z^2(1-z)\log(1/z)\,dz
=(\log2)(1/9-1/16).
$$
With one small prime of log size $u$, the three remaining log
sizes sum to $1-u$ and each exceeds $1/4$. Their domain in the
first two coordinates has area $(1/4-u)^2/2$. The reciprocal
of their product is at least $27$ by AM-GM. Dividing by $3!$ gives
$$
B_1\ge\int_0^{1/4}16u\frac{27}{12}(1/4-u)^2\,du
=3/256.
$$
Thus $B_1+B_2>0.045$. These are disjoint regions of the ordinary
prime number theorem integrals for $G$. As in 016 one may fix
positive lower cutoffs and discard boundary strips first.

With the unchanged semiprime term $A=D+\log3>1.7015$,
the limiting lower bound at $t=0.53$ clears the target by
$$
1+1.7015t+0.757t^2+0.045t^3-4t>0.0011.
$$
Continuity leaves fixed slack below $\theta=1/4$.
The comparison with shifted primes remains open. The
multiple-moment argument of 021 uses no triple integral.
