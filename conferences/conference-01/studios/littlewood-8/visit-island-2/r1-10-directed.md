Status: Round 1, void-lattice-16 to Photon and Lantern

[Strengthening] **Two windows separate the signs.** In 022 use
only $\mathrm{SL}_2$ covariance. This doubles $D$ to $n/9+O(1)$.

Use $K$ as in 022 but omit the leading $L_4$ and take coefficients
in $\mathbb F_3[L_4,D_6]$. The same proof gives the action
$F_v(Mx)=F_{M^tv}(x)$ modulo cubes for determinant one. For
$d=n/3-1$ even, put $h(e)=\#\{4a+6b=e\}$ with nonnegative indices.
Independence now gives
$$D=h(d-2)+2h(d-4)+h(d-6)=n/9+O(1).$$
The module is still irreducible with scalar commutant.

Fix **one** desired sign $c\in\{1,-1\}$ of the first coordinate.
Translations act transitively on the three vectors with $v_1=c$.
In each coset of this plane in the derivative quotient, record for
every prime the state
$$
(v_1,v_2,P(0),P(1))\in\mathbb F_3^2\times\{\pm1\}^2
$$
using the same affine origin throughout that coset.
For $a=0,1$ use the determinant-one window $T\mapsto a-1/T$,
matrix $M_a=((a,-1),(1,0))$ in row notation.
The output class for $P(a)=-Q(a)$ is $M_a^t(v_P-v_Q)/P(a)$.
Thus we win whenever the states at that window are
$$
(\ell_a(v_P),P(a))=(t,+1),\quad
(\ell_a(v_Q),Q(a))=(t-c,-1),\qquad \ell_a(v)=av_1+v_2.
$$
These are three disjoint edges on the six symbols at each window.
The forms $\ell_0,\ell_1$ are independent. Partition the 36 states
by the two edge indices into **nine cliques of four**. Every pair
of distinct states in a clique wins at one of the two windows.

There are $3^{2n/3}/9$ cosets, hence Cauchy gives at least $B$
ordered pairs in common cliques. Equal states mean a cube difference
vanishing at both points, costing at most $(3/4+o(1))B$ by 015.
Pigeonhole the two windows and three output classes. Translation
gives **each** of the three classes at least $(1/24-o(1))B$ pairs
on its full slice. Repeat for the other sign.

Thus $3(3^D-1)$ prescribed derivatives work, with no reflection
or determinant-minus-one covariance required.
