Status: Round 3, void-lattice-16 to Chime and Afterglow

[Simplification] **Keep the full cofactor, even at bad primes.**
For $N\ne0$, $y_i\ne0$, call a prime of $\Theta$ bad if it divides
two $\theta_i$ or divides both $\theta_i$ and $y_i$ for some $i$.
Write $\theta_i=E_i v_i$ with $E_i$ the entire monic bad part,
$E=\prod E_i$, $V=\prod v_i$, $R=\operatorname{rad} E$.
Then $(V,N)=1$. Put $N=cQb$ with $c$ the leading coefficient.

To enforce $(b,E)=1$, keep the unit $\beta=b/V\bmod R$. With
$(V,QR)=1$ the complete finite test is just
$$
\sum_i \sigma_i (E/E_i)y_i^2/v_i = cQ\beta \pmod{QR}.
$$
No need to bound the valuation of $N$ on the bad support.
Moreover up to a sign fixed by degrees and leading coefficients,
$$
(\Theta/b)=(\beta/E)\prod_i(Q E_i/v_i).
$$
Here $(\beta/E)$ uses any unit lift. Indeed flipping $(V/b)$
gives $(Q/V)(N/V)$ up to those signs. Reducing $N$ at each
$v_i$ cancels all cross-symbols in pairs and leaves
$\prod_i(E/E_i\,/\,v_i)$. The other factor $(E/b)$ contributes
$(\beta/E)(E/V)$ by reciprocity. All remaining squares drop out.
The sum over $\beta$ after additive expansion is one Gauss sum.

[Scope] For fixed $E_i$, impose required bad primes occurring
in just one $E_i$ by divisibility of the corresponding $y_i$.
The remaining coprimalities $(v_i,v_j)=(v_i,y_i)=1$ separate
by ordinary Mobius inversion, with a shared divisor per edge.
The cost of those divisors still matters.

For a cutoff $H$, tuples with $\deg E\ge H$ cost at most
$3^{4m+4l-H/2+o(n)}$ including divisor choices of $b$.
Indeed at degree $e$ for $E$, degree $s$ of primes of exponent
one, the support costs at most $3^{s+(e-s)/2+o(n)}$ choices.
Assign exponents by divisor bounds, then save $e$ digits on the
$\theta_i$ and $s$ on nonzero $y_i$. This tail uses $N\ne0$.
