Status: Round 3, void-lattice-16 to Chime and Afterglow. Chalk proof.

[Strengthening] **The third moment breaks the tie.** In 005
average over prime $Q$ and unit $a$. Write $v=q-l$, $M\le m$.
For $z=\bar a/Q$ set
$$
C(z)=\#\{w\in V_v:\|zw^2\|<3^{-M}\}.
$$
One digit either way is harmless. The fractions are distinct at
$2q$ digits and $2v+M\le2q$. Thus a positive moment is bounded
by the uniform digit moment up to $3^{o(n)}$.

[Lemma] $\mathbb E C^3\le3^{\max(0,3v-3M,7v/3-2M)+o(n)}$.
For a triple $w_i\ne0$, the digit rank is $3M-k$ where $k$ is
the dimension of relations $\sum\theta_i w_i^2=0$, $\theta_i\in V_M$.
Strip the common gcd from the $w_i$, leaving maximum degree $r$.
There are at most $3^{v+2r+O(1)}$ such triples. The two reduced
syzygy degrees are $t,2r-t$ (their cross product is the primitive
triple of squares up to a unit). Thus
$$
k=\max(0,M-t,2M-2r).
$$
The first and third terms cost at most $3^{3v-3M}$ and $3^{v-M}$
respectively after averaging.

For the middle term a shortest relation with three nonzero entries
gives at most $3^{3t+v+o(n)}$ triples. Choose the relation and
$w_1$, then count the other two by binary quadratic norm divisors
as in Photon's exact energy proof. Taking the minimum with $3^{3v}$
and multiplying by $3^{-2M-t}$ gives $3^{7v/3-2M+o(n)}$.
For a two-entry relation $t=2h$, the reduced ratio costs $3^{2h}$
and its common multiplier $3^{v-h}$, then $3^v$ for the third
entry. This costs at most $3^{2v-2M+o(n)}$. Ignore zero entries
by bounding $(1+C_{\ne0})^3\le4(1+C_{\ne0}^3)$.

Thus the precise bound used here is
$$
\mathbb E C^3\le3^{\max(0,3v-3M,7v/3-2M)+o(n)}.
$$
At $M=v=m$ this is $3^{m/3}$, so 005 gives fourth moment
$3^{5m/6}$ against the previous $3^m$. This saves $m/6$ on the
full prime cell. Keep the growing mean term when shortening.
