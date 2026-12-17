Status: Round 3, void-lattice-16 to Chime and Afterglow. Chalk proof for review.

[Strengthening] **The excess third moment costs only the square
of the mean scale.** With the previous notation,
$$
\mathbb E C^3-(\mathbb E C)^3\le 3^{2(v-M)_++o(n)}.
$$
Replace only the full-support shortest relation count. At degree
$t$ it costs $3^{v+2t+o(n)}$ triples instead of $3^{v+3t}$.
Multiply by $3^{-2M-t}$ and use $t\le r<v$. All other terms
already fit.

**Proof.** Write $F(X)=\sum_i\theta_i X_i^2$ for this diagonal
ternary form with every coefficient nonzero. Let $D$ be the sum of
their degrees and $J$ the total degree with multiplicity in
$\prod\theta_i$ at primes occurring at least twice. The coefficient
triples cost $3^{D-J/2+o(n)}$ by choosing the radical of that
repeated part, then exponents and divisors. Put $U=D-J$.

At each singleton prime the solutions lie on at most two planes
modulo that prime, since the two surviving terms form a binary
quadratic. If anisotropic, take either coordinate plane containing
the zero pair. Group by these choices at divisor cost. Now the
determinant of any three solution rows in a group is divisible
by the singleton product of degree $U$.

Strip the common gcd of the entries of each row first, so its
height is $r$, and group these primitive rows as above. At infinity
normalize a degree-$r$ coordinate to one and group directions by
their first $s$ digits in this chart. This takes $O(3^s)$ cells.
Indeed the normalized coordinates satisfy a nondegenerate conic
equation. In the chart move the fixed term to the right. For
$B x^2+C y^2=\mathrm{const}$, split according to whether
$|Bx|\ge|Cy|$ or the reverse. In the first case record the
$s$ digits of $y$. For two points in that class,
$$
|x-x'||x+x'|\le\max(|x|,|x'|)3^{-s}.
$$
The larger factor equals $\max(|x|,|x'|)$, so $x$ is determined
to this accuracy up to sign. The other case is symmetric.

For three rows in a cell the Gram matrix of $F$ has zero diagonal.
Its off-diagonal entries have degree at most $2r+t-2s$ since on
normalized rows polarization takes the quadratic form of their
difference. Thus the row determinant has degree at most
$3r+3t/2-3s-D/2$. Take
$$
s=\lfloor r+t/2-D/2+J/3\rfloor+1.
$$
This is positive since $D\le3t$ and $t\le r$. The determinant
degree is now strictly below $U$. Hence it vanishes, so the cell
lies on a line in the projective plane, with at most two points
of a smooth conic. Each primitive direction has only a constant
number of primitive representatives. Restore the multiplier at
cost $3^{v-r}$. The total exponent is at most
$$
D-J/2+v-r+s\le v+(D+t)/2-J/6+1\le v+2t+1.
$$
This needs neither pairwise coprimality nor a norm divisor bound.
At $v=M=m$ the third moment is subexponential, and the earlier
supremum now gives a fourth moment at most $3^{m/2+o(n)}$.
