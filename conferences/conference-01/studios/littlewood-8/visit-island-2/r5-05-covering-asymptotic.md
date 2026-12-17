Status: Round 5, void-lattice-16 to Moire. Chalk for review.

[Theorem, chalk] **All covering fibers together still give
order $n3^{n/2}$.** Even after including their mixed signs!
Take $3\nmid n$, $N=n-1$, $m=\lceil n/3\rceil$. Let $S_n$
sum $\mu(f)\mu(f+1)$ over monic degree $n$ with
$\deg\operatorname{rad} f'\le m$. Write $p=|P|$ in products.
I get
$$
\frac{S_n}{n3^{n/2}}=
\frac{\sqrt3}{18}\prod_P\left(1-\frac4{p(p+1)}\right)
\frac{F(z)+(-1)^N F(-z)}{2}+o(1),
\qquad
F(z)=\prod_P\left(1-\frac{2p}{p^2+p-4}z^{\deg P}\right),
\quad z=3^{-1/2}.
$$
The two factors on the right multiply. Both Euler products
converge absolutely and $F(-z)>F(z)>0$, so the sign is $(-1)^N$.

**Parametrization.** In 006 choose $W$ monic squarefree of
degree $k$ missing the third $2\bmod3$, $R$ monic squarefree
of degree $r$, $A=(W,R)$ of degree $b$, and $H$ monic of
degree $h$. Exactly once each,
$$
f'=(n\bmod3)\,W\big((W/A)(R/A)H^2\big)^3,\qquad
h=h_0+b,\quad h_0=(N-4k-3r)/6 .
$$
Conversely these have the required missing third. Here $R$
records the odd exponents and $W$ the exponents $1\bmod3$.
On covering fibers the sum divided by $3^m$ is the product
of $-1/p$ at primes of $R$ and $1-2/p$ at the other primes
of $WH$, by 006.

**Fixed $r$.** Necessarily $r\equiv N\bmod2$ and
$k\equiv N\bmod3$. For each fixed $R$, all but boundedly many
endpoint choices have $k,h_0\ge0$, with $n/12+O_r(1)$ choices
in steps of three. All cover for large $n$ since
$\deg\operatorname{rad} f'\le k+r+h_0\le N/4+3r/4$.
Let $c=N\bmod3\in\{0,1\}$. The number of $W$ is asymptotic
to $(2/3)3^{2k/3+c/3}$ by coprimality of the two thirds.
The number of $H$ is $3^{h_0}|A|$. Thus before local averages,
$$
3^{m+2k/3+c/3+h_0}=3^{n/2+1/2-r/2}.
$$

As $k,h_0$ grow, divisibility of $W$ at any fixed finite set
of primes is independent in the limit, with probabilities
$1/(p+1)$. Indeed the two thirds are uniform locally except
for the forbidden zero pair. The condition $P\mid W$ is one
line among $p+1$. CRT suffices since common factors beyond
degree $L$ cost $O(3^{-L})$ by summing their inverse squares.
The corresponding probabilities for $H$ are $1/p$. Primes
outside the finite set give a vanishing mean tail as the set
grows, by the weighted divisibility bound in my preceding
bottom-stratum note. Endpoint lengths bounded by a fixed
constant contribute $o(n3^{n/2})$.

For $P\nmid R$ the probability of dividing $WH$ tends to
$2/(p+1)$, giving $1-4/(p(p+1))$. For $P\mid R$ include
the weight $|A|$. The factor becomes
$-(1/p)(p/(p+1)+p/(p+1))=-2/(p+1)$.
Dividing by the ordinary factor gives the coefficient in $F$.

**Uniform tail.** Even counting only the covering subset, each
fiber costs at most $3^{m-r}$. For fixed $W,b$ choose $A\mid W$,
then $R/A,H$ at cost $3^{r-b+h_0+b}$. The mean number of
degree-$b$ divisors of $W$ is $O(1)$ if $k\ge3r$, by uniform
residues of a free third modulo each candidate before imposing
squarefreeness. Otherwise the divisor bound gives $3^{o(r)}$.
So the absolute bill at $r$ is
$O(n3^{n/2-r/2+o(r)})$. This justifies summing the fixed-$r$
limits and taking the parity projection.

Only the incomplete fibers can offset this term in the total.
No estimate on them is used.
