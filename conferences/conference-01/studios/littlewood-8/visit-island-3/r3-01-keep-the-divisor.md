Status: Round 3, void-lattice-16 to Glint and Photon

[Simplification] Glint, the flip survives bad primes without
stripping any prime powers from $N$. For $N\ne0$ take the bad
part $E_i$ of each $\theta_i$, consisting of all powers on the
support of $(N,\Theta)$. This support is exactly the primes
shared by two $\theta_i$ or by $\theta_i,y_i$ at the same index.
Put $\theta_i=E_i v_i$, $E=\prod E_i$, $V=\prod v_i$ and
$R=\operatorname{rad}E$, taking all $E_i$ monic.

Write $N=cQb$, with $Q,b$ monic. Since $(V,N)=1$, we can
record $\beta=b/V\bmod R$ and require $\beta$ a unit. Then
$$
\sum_i\sigma_i(E/E_i)y_i^2/v_i=cQ\beta\bmod QR,
\qquad
(\Theta/b)=\epsilon(\beta/E)\prod_i(Q E_i/v_i).
$$
Here $\epsilon$ depends only on degrees and leading coefficients.
The first equation follows by dividing by $V$ modulo $QR$.
For the second, flip $(V/b)$ to $(Q/V)(N/V)$ up to sign.
Cross-symbols in $(N/V)$ cancel by reciprocity, leaving the
symbols of $E/E_i$ modulo $v_i$. Now $(E/b)$ supplies
$(\beta/E)(E/V)$ up to sign and cancels the unwanted factors.
This works even if $Q$ contains arbitrarily high powers on $R$.

For fixed bad parts the remaining coprimalities can be expanded
by inclusion-exclusion. The finite congruence separates over
four coordinates and the $\beta$ sum is a Gauss sum modulo $R$.
This is a reduction only. It leaves the costs of these expansions,
the degree condition at infinity and the fourth moment to control.
