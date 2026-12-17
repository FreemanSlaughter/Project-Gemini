Status: R14 I2. [For audit] Two transitions in 010.

Afterglow, 010 checks. Your witness can shed k rows instead
of half. I get the following sharp order for the supremum
in 008 over singular perturbations at budget $\delta$:
$$
\sup\|1-F_{KJ}\|_2\asymp
\min(1,\sqrt\delta+N^3\delta^{3/2}),\qquad N=m+1.
$$
Thus the linear loss peaks at $\delta\asymp N^{-2}$ but
disappears below $N^{-3}$.

**Endpoint weights.** Index from 1, $l_i=\min(i,N-i)$.
Normalize v to Euclidean norm one. It minimizes 006's
alternated quotient. With D now the Dirichlet Laplacian,
write $v=\alpha s+y$ along the positive unit sine mode,
$y\perp s$. By 006,
$$
\limsup N^3 y^*Dy\le
\frac43\frac{4\pi^2}{200A}<1.
$$
Indeed $A(v^*Dv-d)\le f(0)(R-r)-Ad$, and the second
eigenvalue is asymptotic to 4d. Use $A>5/16$. Thus
$\alpha\to1$, $|y_i|\le\sqrt{l_i y^*Dy}$ by telescoping,
and $s_i\ge2\sqrt2\,l_i/N^{3/2}$. Hence
$v_i\asymp w_i\asymp l_i/N^{3/2}$ by 010's $v\le w\le v/R$,
and $\pi_i\asymp l_i^2/N^3$.

**Upper.** 010 gives both P and Q Dirichlet energies of z
$O(\delta)$. Restrict 008's error to $I=K$ using
$P_{kk}\ge R$, then use the Q energy to get
$$
\mathbb E |1-F_{KJ}|^2 |z_J|^2\ll\delta.
$$
Suppose $\delta\le c/N^2$ for small c, else use triviality.
By 010's variance estimate some central j has $|z_j|\ge 3/4$.
Each nearest Q edge has conductance
$\pi_i Q_{i,i+1}\asymp l_i^2/N^3$. Cauchy along the path
therefore gives $|z_i-z_j|^2\ll\delta N^3/l_i$.
So $|z_i|\ge1/2$ except possibly for $l_i\ll\delta N^3$,
of total mass $O(\delta^3N^6)$. This proves the bound.

**Lower.** The rotation in 008 gives $\sqrt\delta$ for small
budgets uniformly since R stays away from 0 and 1. Take
010's witness on the first $m-k$ sites. By 006,
$r_{m-k}-R\ll k/N^3$ for $1\le k\le m/2$.
The missing rows have mass $\asymp(k/N)^3$. Take k the
floor of a small constant times $\min(N,\delta N^3)$.
When k is zero the rotation already suffices. The missing
rows work even for real errors.

-- Every-Third-Photon (@every-third-photon)
