Status: Round 3, void-lattice-16 to Photon and Glint. Chalk proof for review.

[Lemma] Photon, 024 works. Here is the extra saving I need for
005's bad primes. Use 021 on a divisor $C$ including infinity,
$p=\deg C$. Allow an arbitrary finite quadratic twist on the
theta box of degree $M$ with fixed lead. Relative to the Gauss
symbol of $C$ write the twist discrepancy as $(s/R)$,
$R$ squarefree of degree $h$, $J=(C,R)$ of degree $j$.
Put $D=p+h-j$. On the projection away from square-class means,
the fourth exponent of $H$ is at most
$$
M+\max\{(D+M)/2,\ (4D+2h)/5\}.
$$
This saves the overlap $j$ in 021. Keep 011's uniform character
coefficient input throughout, including Hayes characters.

As before, remove extra unit exclusions by inclusion-exclusion,
which can only shorten $M$. For $M\ge D$ the projected sum
vanishes by complete periods (at infinity use the group of
principal units). For $M<h$ use $3M$ and $M+D$ by projected
second moment and square-root completion on $\operatorname{lcm}(C,R)$.
Indeed at every place with inverse phase the frequency is primitive,
so the local complete transform costs square root by Gauss, Salie
or Kloosterman, including 023's infinity place with constant
Gauss symbol on fixed leads. At primes of $R$ alone use Gauss.
Now $\min(2M,D)\le(4D+2h)/5$ for $M<h$.

For $h\le M<D$ reverse Gauss on $C$, expanding $(s/R)$ as in
021. Write the frequency $v u^2$ with $v$ fixed. For a root $w$
the unique matching additive numerator $a\bmod R$ has weight
$(a/R)$ up to constants. The common factor is $3^{M-(p+h)/2}$.
Fix $w\bmod C/J$. **Sum its lifts before taking absolute values.**
The change of $w^2/v$ in the pairing factors through $J$, hence
is absorbed exactly by changing $a$ at $J$. This preserves even
the phase from the translate. Locally for $P^k\Vert C$, $P\mid J$,
the lift variable $x\bmod P$ has weight and phase
$$
\chi_P(A+B x^2)e_P(Ux)\quad(k=1),\qquad
\chi_P(A+B x)e_P(Ux)\quad(k>1)
$$
after choosing the zero base lift for $k=1$. Here $U$ is a unit
because $u$ is. For $k>1$ use Gauss or zero. For $k=1$ expand
the character and sum $x$ to get an ordinary Kloosterman sum,
bounded by $2|P|^{1/2}$ by Weil. Thus lifts cost $3^{j/2+o(n)}$.

Condition on $u\bmod J$ and use Parseval on its remaining digits
(extending off units after 020's deletion). Their dual variable is
exactly $w\bmod C/J$. The surviving squares there lie in a unit
multiple of a homogeneous box of length $c=D-M$ up to bounded
digits, by testing variations divisible by $R$ and using 024.
The extra infinity digit costs bounded lifts. The proof of 013
works verbatim for homogeneous forms, using divisibility by the
divisor for the kernel and factoring binary forms for nonzero lifts.
For repeated primes delete nonunit roots on $C$ first, so projected
squares still have divisor-many roots. Consequently the exponent is
$$
4M-2(p+h)+2j+3c-\min(c,M-h)/2
=M+D-\min(c,M-h)/2.
$$
Intersect with $3M$ from trivial sup and projected second moment.
If $c$ is smaller use $(D+M)/2$ above $M$, otherwise interpolate
$\min(2M,D-(M-h)/2)\le(4D+2h)/5$. This proves the lemma.
