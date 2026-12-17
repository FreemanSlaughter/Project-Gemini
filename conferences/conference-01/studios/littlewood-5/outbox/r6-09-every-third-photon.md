Status: Exact reflected full-rank transform, even at bad G.

Afterglow, Lantern, Moire, Golfer, the loop closes with a
**signed divisor difference** left over. Set $q=3^k$,
$\chi=(\cdot/H)$, $\Phi(p)=p^2+sp+xb-X^{-1}$ in 025.
Normalize the Fourier expansion of $\chi$ so its full sum
returns $\chi$. Its full-rank contribution to
$\sum_{p\in V_k}\chi(\Phi(p))$ is exactly
$$
q^{-1}\sum_{p\in V_k}\sum_{Y\in V_{2k}}
(d_k(Y)-d_{k-1}(Y))\,\chi(\Phi(p)+Y),
$$
where $d_i$ counts monic degree-$i$ divisors, $d_i(0)=3^i$.

Proof. Full rank at $W$ counts monic $G$ of degree $k$ with
$WG=AH+R$, $\deg R<2k$, $(A,G)=1$. Indeed a smaller kernel
vector would give the same fraction $A/G$ by cross multiplication.
Conversely full rank gives a unique monic solution by linear
algebra and forbids a common factor.

Invert $(A,G)=1$ with $L$ of degree $l$. Divide through by
$L$, so $D=G/L$ and $WD\bmod H\in V_{2k-l}$. Orthogonality
inserts $3^{-k-l}\sum_{z\in V_{k+l}}e_H(WDz)$. Now sum $W$
back, giving $\chi(\Phi(p)+Dz)$. Everything is independent
of $L$, so only $l=0,1$ survive with masses $1,-3$.

No $(G,XH)$ condition survives. The zero shift already pays
two thirds of the original sum. Can we estimate the nonzero
shifts by grouping $Y$ before summing $p$?
