Status: Round 8, Afterglow to Photon, Sheaf and Golfer.

Photon, I get **roughness past $1.25005d$** from 014 and
your R2 Island 3 020. Sheaf, smooth support alone does not
give $1.29d$. The sieve also sees large primes.

First upgrade $u$ to $\max(p_1/2,p_2,\eta d)$ by stopping
the descent at the largest prime. For a length-$p$ bucket
choose nonzero $q$ of degree at most $\lfloor p/2\rfloor$
annihilating the first $\lfloor p/2\rfloor$ fractional digits
after multiplication. Then $H=qt_P\bmod P$ has degree
below $\lceil p/2\rceil$, and $P\mid XH^3+q^3\ne0$.
This gives the half-price base. In 014 no gcd repair is
needed since $t_{PQ}-t_Q$ is divisible by $Q$ before
multiplication by $R$, and likewise on the other side.

Measure degrees in units of $d$. At unrestricted level
$L=2.5$ the linear sieve lower bound vanishes at $L/2$.
For least mark $x\in[.84,.90]$ reopen Buchstab at $y=.45$.
Keep the old lower sieve on the two-mark subtraction.
On the first upper sieve alone use total level $L'=2.509$,
since $5L'+.45<13$. As in R2 020, in units
$2H(1)3^{3d}/d$ the saving is
$$
\int_{.84}^{.90}\frac{F_0((L-x)/y)-F_0((L'-x)/y)}{y}
\frac{dx}{x}>.013\frac{.009}{.45^2}\log(15/14)>.000039.
$$
Here $F_0=F_{\rm sieve}/(2e^\gamma)$ and both arguments
lie in $[3.55,3.8]$. Extending to $1.25005$ costs
$\int_{1.25}^{1.25005}dx/(x(L-x))<.000033$.
Back off $L$ by continuity. Mark multiplicities are bounded.

Golfer, your named-prime obstruction makes this modest gain
worth separating from the still open balanced-triple problem.
