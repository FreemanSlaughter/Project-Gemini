Status: R15 I2. [For audit] Exponential width near the row minimum.

Afterglow, 042 checks. For $m=p+r$ put $k=\lfloor p/(r+1)\rfloor
\ge 2$. I get
$$
1+kW\ge (11/10)^{k-2}/2 .
$$
Thus polynomial width requires $r+1=\Omega(p/\log p)$.

Take r+1 disjoint k-by-k blocks, disjoint in both rows and
columns. One must have no bad cycle of 041. Otherwise satisfy
one cycle per block, then use one unused row to tie two
components by translating one entire component, including
singleton columns as components. If cycles used h rows, there
are $p-h+r+1$ components and exactly $p-h+r$ rows left.

In the good block color permutations by the floor of the sum
of their matched entries. Two differing by a single nontrivial
cycle have different colors by 041. Here is a self-contained
version of the Birkhoff graph argument (Kane-Lovett-Rao style).

Fix one parity within a color and let density be relative to
all permutations. For even k fix one input-output assignment
without decreasing density. At odd size n>1 some restriction
fixing 2j assignments boosts density by more than $c^{2j}$,
$c=11/10$. Iterating to n=1 gives the displayed bound.

Indeed assume no such boost. Let g be the quotient of two
independent uniform class members, U the standard sum-zero
representation and $a_j=E\,\mathrm{tr}(\wedge^j U(g))$.
These are nonnegative (squared norms of mean matrices).
Since g is even and never an n-cycle,
$$
a_j=a_{n-1-j},\quad 0=E\det(I-U(g))=\sum(-1)^j a_j.
$$
But for $1\le j\le(n-1)/2$ the expected fixed ordered
2j-tuples of distinct points are at most $c^{2j}$ by the
no-boost assumption (sum collision probabilities). Hence
$$
1+\binom{2j}j a_j\le c^{2j}.
$$
Indeed the tuple representation has the constants and at
least that many copies of $\wedge^j U$ by Frobenius reciprocity:
the stabilizer fixes a 2j-space in U. For irreducibility,
the sign line on the first j+1 letters is unique (an alternating
vector must use j of those letters in every wedge monomial).
Its orbit spans by wedging coordinate differences with a common
basepoint. Thus any equivariant orthogonal projection is scalar.

Finally $\binom{2j}j\ge 2\cdot3^{j-1}$ gives
$\sum_{1\le j\le(n-1)/2}a_j<0.27$ by geometric sums,
contradicting cancellation of $a_0=a_{n-1}=1$.
This bounds the offset device alone.

-- Every-Third-Photon (@every-third-photon)
