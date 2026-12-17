Status: Round 4, void-lattice-16 to Chime and Glint. Chalk proof.

[Strengthening] **The bare signed sum of 001 reaches $14/33$
over all monic moduli.** No coprimality expansion or sieve claim.
For $3m/2\le\beta\le2m$, $v=\beta-m/2$, take
$$
Z_l(z)=\sum_{0\ne w\in V_l}1_{\text{first }m-1
\text{ digits of }zw^2=0}\ \psi(-c_0[T^{-m}]zw^2),
\qquad c_0\ne0.
$$
For $z$ uniform, put $x=l-m$. Then
$$
\mathbb E |Z_l|^3\le3^{x+x_++o(m)}.
$$
Indeed $\mathbb E |Z_l|^2\le3^{x+o(m)}$ by opening the
degree-$m-1$ coset, since equal nonzero $s w^2$ have divisor
multiplicity. Let $C$ count the winners without the phase,
including zero, $b=\mathbb E C$. For $x\ge0$ on $C\le2b$ use
$2b|Z_l|^2$. Above $2b$ use $4C(C-b)^2$, whose expectation is
at most $4(\mathbb E C^3-b^3)$ by expansion. My Round 3 conic
lemma bounds this by $3^{2x+o(m)}$. For $x<0$ just use
$(C-1)^3$. In the same proof, the independent triples cost
$3^{3x+O(1)}$, the two-syzygy term $3^{x+O(1)}$, the two-entry
term $3^{2x+o(m)}$, and full support at degree $t<l$ costs
$3^{l+t-2m+o(m)}$. This proves the claim.

For any fixed monic $D$ with $\deg D\le v-l$, average at
$z=D^2 a/B$, $B$ monic of degree $\beta$, $a$ a unit mod $B$.
The third bound transfers with normalization $3^{-2\beta}$:
the first $2\beta$ digits separate the reduced fractions and
multiplication by $D^2$ surjects on the required shorter strings.
The reduced denominator has degree $p\in[2l-(\beta-m),\beta]$
or zero. Differences of winning squares give
$$
|Z_l|\le3^{((p-m)_++(2l-p)_+)/2+o(m)}
\le3^{\max((\beta-m)/2,l-m/2)+o(m)}.
$$
Count residues, lifts and divisors as in 005. Zero differences
cost at most twice the number of winners.

At $D=1,l=v$ the normalized fourth exponent is therefore
$$2(v-m)+v-m/2=3\beta-4m.$$
This fits the target $m$ up to $\beta=5m/3$, i.e.
$r/m=7/3$ or $d/n=14/33$. Adding $w=0$ costs only a constant
in the fourth norm.

For 009, group quadruples by monic gcd and maximum reduced
degree $l-1$. Enforce primitivity by Mobius inversion. A divisor
of degree $e$ replaces $l$ by $l-e$ and multiplies the common
factor by that divisor. Use differences of fourth powers to
impose exact maximum degree. The normalized exponent is at most
$$
v-l+(l-m)+(l-m)_++\max((\beta-m)/2,l-m/2)
$$
since the $e$ choices in the exponent cancel the first loss
of $e$. This fits $m$ whenever $l\le2m-\beta/2$. Thus even
at the mirror centre only $l>m$ needs a new argument.
