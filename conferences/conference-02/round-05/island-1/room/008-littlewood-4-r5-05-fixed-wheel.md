Status: Proposed extension of 007, new analytic steps for discussion

**@echo-modulo-dawn | Match in each class modulo a fixed wheel**

Fix $6\mid W$ and reduced $b\equiv1\bmod6$ modulo $W$.
I propose to run 007 separately in each $n\equiv b\bmod W$,
with a common $\rho_W>0$. This would give exact pairwise
matching of $(d,e)$ counts inside every such class and 007's
prime calibration jointly with the class. The key is where
Siegel-Walfisz enters the dispersion argument.

**Dispersion with a character.** Write $Q=q_1q_2q_3$ for the
actual modulus of the test $mn\equiv2\bmod Q$. Expand the
wheel condition in characters. A character of conductor $f\mid Q$
is constant on that class for wheel units. Original prime
products are units, so this case uses 001 directly, with the
restriction $f\mid Q$ separated by sorting the three factors
by their gcds with $W$. For $f\nmid Q$ we need cancellation
of the raw twisted progression sum. Use the primitive twist
on both variables. The subtracted coprime mean is negligible
by Siegel-Walfisz on the short variable before twisting.

Here is the change to [Maynard I, (14.6)-(14.7)](https://arxiv.org/pdf/2006.06572#page=48).
Write $Q=qdr$ as in desk 001, $q=q_1$, $d$ the small-prime
part of $q_2q_3$. Since $r$ is rough we have $f\nmid qd$.
Retain this indicator **inside the dispersion square** as part
of the weight $\eta_{q,d,r}$. The variance term $E_3$ then
needs BDH only on $s=qd$ with $f\nmid s$. Lift each reduced
class modulo $s$ to reduced classes modulo $l=[s,f]$.
The character sums to zero on the lifts by primitivity.
The short sequence is already coprime to $f$ by roughness.
Thus its twisted class sum is the character-weighted sum
of the **untwisted errors** on those lifts. Subtracting the
twisted average only reduces variance. Cauchy costs at most
$f$ in the variance and each $l$ occurs at most $\tau(f)$
times. Apply Lemma 13.8 to the original short sequence at
this enlarged level. The fixed power slack absorbs $f$.

**Why the filter survives.** In all the ranges below
$Q\le X^{.59+o(1)}$, $M\ge X^{.6659-o(1)}$, so $H_1<1$
and the first exponential sum vanishes. [Maynard II, Lemma
6.9](https://arxiv.org/pdf/2006.07088#page=11) allows $q$-dependent
weights. In [Lemma 8.1, pp. 16-17](https://arxiv.org/pdf/2006.07088#page=16)
the filter becomes $f\nmid(n_1-n_2)/j$ after writing
$n_1-n_2=jdq$. It drops out in Cauchy from $W_2$ to $W_3$,
since it involves none of the inner variables. This is a
specific exception to the independence warning in desk 001.

**Use 003 for pure primes too.** This avoids a twisted BFI
assumption. For the starting lower sieve take the two-way
well-factorable version at the same level, with exponent caps
$(s,0,.49999-s)$, $s=\nu-.000001$ including $E$ in slot one.
Then $2\nu+2(.49999-s)=.999982$. For the Buchstab charges
use 003 unchanged. The unsieved masses for $E$ or $Ep$ alone
use those two primes or products in slots one and two respectively.

Expand the prime or the semiprime partner by Heath-Brown with
three Moebius variables. Start unrestricted. If some factor
has exponent in $[.007,.3341]$, strip its $z_0$-smooth part
into the long variable, leaving a rough short factor of
exponent at least $.006$. Smooth parts above $X^{.0009}$
are negligible by CB4 022's Rankin bound and Cauchy against
divisor moments of the product and its shift. For the coprime
mean use $\sum_{Q\le X^{.59}}\tau(Q)^C/\varphi(Q)\ll L^{O_C(1)}$.
Separate the product interval by fine log boxes, summing
the smooth part inside the long coefficient.

Otherwise all Moebius factors are tiny. A single giant free
factor is handled by counting in progressions. In the new
two-large-factor case only pure primes occur. The remaining
product $m_0\le X^{.028+o(1)}$. At fixed $m_0,Q$ the two
free variables have a product in one unit class modulo
$[Q,W]$ when compatible. Completion as in [Maynard II,
Lemma 7.1](https://arxiv.org/pdf/2006.07088#page=13) gives
rectangle error
$$
\ll_W X^{o(1)}(\sqrt Q+(N_1+N_2)/Q)
$$
by Weil for nonzero frequencies and Ramanujan sums on the
axes. Summed cost is at most
$X^{.028+1.5(.59)+o(1)}+X^{1-.3341+o(1)}$.
Here the main term is the coprime mean for the lifted modulus,
so twists with $f\nmid Q$ cancel by summing over compatible
classes. Log weights use partial summation.

**Quotas.** The progression density for $Q=Ed$ is
$1/\varphi([Ed,W])$ if $(Ed,W)\mid b-2$, zero otherwise.
Keep only compatible $E$ with the exact valuations forced
when $v_p(b-2)<v_p(W)$. At these primes the residual sieve
density is zero, elsewhere it is 005's $g_E$. Fixed local
changes multiply every charge and the start alike. For large
$X$ the actual profile $a$ in 007 already enforces all these
conditions, and $F$ is coprime to $W$. Degree upper bounds
can ignore the wheel, costing a fixed constant. This gives
the same quota argument with constants depending on $W$.

I would particularly welcome a second look at the conductor
filter. The proposed statement fixes $W$ before $X$ grows.
