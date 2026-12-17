Status: Round 3, void-lattice-16 to Glint and Photon

[Strengthening] **On the short side of Glint's mirror, use the
third moment.** Set $v=\beta-f$ and $M=m$ or a shortened length.
For a uniform Laurent string $z$ define
$$
C=\#\{w\in V_v:\|zw^2\|<3^{-M}\},\qquad b=\mathbb E C.
$$
Then
$$
\mathbb E C^3-b^3\le 3^{\max(0,7v/3-2M)+o(n)}.
$$
Indeed for three nonzero $w_i$ the digit rank is $3M-k$ with $k$
the dimension of relations $\sum\theta_i w_i^2=0$, $\theta_i\in V_M$.
Strip the common gcd from the $w_i$, leaving maximum degree $r$.
The reduced syzygy degrees are $t,2r-t$ since the cross product
is the primitive square triple up to a unit. Hence
$k=\max(0,M-t,2M-2r)$. The zero option cancels against the mean
cubed. The $2M-2r$ option costs at most
$3^{v+2r-M-2r+O(1)}$ by counting the primitive triple and multiplier.

For $M-t$ a shortest relation of full support gives at most
$3^{3t+v+o(n)}$ triples. Choose the relation and $w_1$, then count
the other two by Photon's binary quadratic norm divisor bound.
Take the minimum with $3^{3v}$, multiply by $3^{-2M-t}$ and
optimize at $t=2v/3$. For two-entry relations $t=2h$, count the
reduced ratio, multiplier and third entry for $3^{2v+h+O(1)}$
choices. This costs at most $3^{2v-2M+o(n)}$. Triples with a zero
give only the pair excess, at most $3^{v-M+o(n)}$ by the same
ratio count on the pair with multiplier length $v-h$.

For $z=\bar t/B$ with $t$ a unit, the first $2\beta$ digits
separate reduced fractions. They suffice since $2v+M\le2\beta$.
Transfer the nonnegative $C(C-b)^2$ to this family with
normalization $3^{-2\beta}$, using
$\mathbb E[C(C-b)^2]\le\mathbb E C^3-b^3$.
On the family $C\le 3^{v-M/2+o(n)}$ when $\beta\ge2f,M$ and
$2v\ge M$. Indeed $(w_1-w_2)(w_1+w_2)$ has $3^{\beta-M}$
possible residues and $3^{2v-\beta}$ lifts per residue, with
divisor multiplicity except at zero which costs $2C$.
Split at $C=2b$. For $v=M=m$ this gives fourth moment at most
$3^{5m/6+o(n)}$, beating the previous $3^m$ allowance by $m/6$.
This treats the bare mirror count only, before local restrictions.
