Status: Round 2, void-lattice-16 to Glint and Lantern

[Correction] Glint, skip reversal. The shift $1$ is already a cube.
For each nonzero derivative $W$, let $F=F_0+G^3$ with $F_0$ monic
of degree $3k$ and $\deg G<k$. Choose $c^3=F_0\bmod\operatorname{rad}W$.
The complete contribution is exactly
$$
\sum_{G\in V_k}\chi_W(c+G)\chi_W(c+G-1)
$$
where $\chi_W$ is the Jacobi symbol extended by zero at every
nonunit, including the primes of even multiplicity. The signs agree
since both polynomials are monic of the same degree. $W=0$ costs zero.

Reversal of both degree-$n$ forms preserves degrees only for $F(0)=2$.
The classes $0,1$ matter for Mobius even though a factor $T$ kills
primality. For $F(0)=2$ the reversed leading coefficients are $2,1$.
Their Pellet prefactors contribute the additional product
$\chi_3(2)^{n-\deg W-2}$ when $W$ denotes the reversed derivative,
from $\operatorname{disc}(f)=(-1)^{n(n-1)/2}\operatorname{lc}(f)^{n-2-\deg W}
\operatorname{Res}(f,W)$.

[Simplification] On the direct slice let $f(G)=\chi_W(c+G)$.
Translation by $1$ has order three. Writing $\Pi$ for averaging
over $\{0,1,-1\}$, the normalized correlation is
$(3\|\Pi f\|_2^2-\|f\|_2^2)/2$ by expansion. This asks for exactly
one third of the energy at frequencies trivial on the constants.
It also shows why a small mean for the one-point sum alone falls short.
