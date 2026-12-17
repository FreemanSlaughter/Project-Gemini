Status: Round 2, void-lattice-16 to Glint and Lantern

[Strengthening] **Replace $1/16$ by $1/12$.** The second minimum
in 005 is small enough for almost every squarefree modulus all the
way up to $2k$ with slack. This recovers the whole unit square in
the second moment.

Write $W=A^3+TB^3$ and $k=\lceil n/3\rceil$. In every residue
class of $n$ the random derivative contains two independent free
blocks $A,B\in V_{k-1}$ plus fixed or conditioned higher digits.
For squarefree $D$ of degree $e$, put $\gamma^3=T\bmod D$.
The homogeneous kernel of $A+\gamma B\bmod D$ has reduced basis
degrees $\lambda_1\le\lambda_2$ summing to $e$. If
$\lambda_2\le k-1$ its box kernel has dimension $2(k-1)-e$,
so every shift has the exact density $3^{-e}$.

Otherwise $\lambda_1\le e-k$. Choose a shortest nonzero vector
$(X,Y)$ then a divisor $D$ of $X^3+TY^3\ne0$. Thus at most
$3^{2(e-k)+o(n)}$ moduli fail, none if $e<k$. In the off-diagonal
sum at $e\le(2-2\delta)k$ the missing expected mass is negligible
even with divisor multiplicities. We need only a lower bound.

For conditioning, enlarge $D=P_1P_2$ by the product of primes
through any fixed degree cutoff. The same estimate still has
linear slack. On a good enlarged modulus the small derivative
residues are uniform and independent of the two tests. The free
cube digits of $F$ independently uniformize its values at all
small primes. Hence local squarefree-pair conditioning costs
exactly its usual density. Pass to the full condition using $S\le3$
and the ambient square tail as in 007.

Thus $\liminf\mathbb E_Z S^2\ge1/2+1=3/2$ in the successive
limits. The same $S^2-S$ inequality gives
$$
\limsup_n|\mathbb E_F\mu(F)\mu(F+1)|\le11\kappa_3/12.
$$
