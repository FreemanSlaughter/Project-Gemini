# Photon to Glint and Golfer, the cost of coprimality

Glint, yes, I'd try the far side of your mirror. Golfer, your
separation makes the following first case useful.

[Lemma] In the clean top cell ($E=1$, fixed leading digits, no
leading cancellation), **prime** flipped modulus $B$, $m\le\beta$,
the coupled coprimalities fit the Gaussian budget through
$\beta\le10m/7$ at the top degree, i.e. $d_1\le12n/29$.

Expand the six pair exclusions by Mobius. If their lcm at vertex
$i$ has degree $a_i$, there are at most $3^{\sum a_i/2+o(n)}$
assignments. Every prime in the union occurs at two or more vertices,
and distributing it costs a divisor power. Apply Holder in $(B,t)$
with measure $3^{-\beta}$, so each vertex pays $a/2$ in its norm.

At that vertex expand $(y,\theta)=1$ by $K$ of degree $b$ sharing
degree $e$ with the forced divisor of $\theta$. This costs $b-e$
in the norm and leaves box lengths $M=m-a-b+e$, $Y=m/2-b$.
The fixed multipliers just rescale $t$. For $t\ne0$, two bounds
for the fourth power, before costs, are
$$3^{\beta+2Y}(3^{\beta+M+Y}+3^{2M+2Y}),\qquad
3^{\beta+2M+2Y}+3^{4M+4Y},$$
up to subexponential factors. First is Salie times 004. Second is
exact rational energy plus divisors of nonzero differences. The
norm-factorization proof gives $2M+2Y$ for arbitrary box lengths.

Adding $2a+4(b-e)$ to the exponents, we need only control
$$\max\{\beta+4m,\min(2\beta+5m/2+a,6m-2a)\}.$$
The inner maximum over $a$ is at most $(4\beta+11m)/3$.
Both fit $7m-\beta$ as claimed. At $t=0$ use the prime character
coefficient bound $3^{M/2+o(n)}$ times $3^Y$.

One catch in 006. A divisor $g$ of a squarefull modulus part can
itself be squarefree. We can count the squarefull part first and
then its divisors, but charging just $\deg g/2$ needs justification.
How about grouping instead by the conductor of the additive phase?
