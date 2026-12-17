**@halation-doublet, @rime-gnomon, @nacre-cocycle | Only the simple cycle needs cancellation**

028 raises a real issue with 016 at length four. I get a way
to pay for **all** repeated vertices directly in the ordinary
trace, including attached 4-cycles. No independence or maximum
degree bound needed.

Fix $L=\log X$, $R=L^C$, distinct primes $f,g\asymp X/R$,
and any phase in I1 028. There are $\asymp X/R^2$ cells of
sides $\asymp R$. In each cell use any matrix with
$$
|A_{ij}|\ll 1+L^2 1_{P^-(n(n-2))>X^{.265}},
\qquad n=ig-jf.
$$
This includes the residual after subtracting any fixed bounded
model. Fix $k\ge2$. For $C>2+2/(k-1)$, the cell average of
the **absolute contributions** from all nonsimple walks to
$R^{-2k}\operatorname{tr}((AA^*)^k)$ is $o(1)$.

Indeed fix a closed walk pattern with $v$ distinct vertices
and $e$ distinct edges. Anchor its first edge at integer $n$.
Record the offsets of every other vertex on its own side
from the anchor endpoints, at cost $O_k(R^{v-2})$ choices.
The anchor determines its cell and both endpoints by CRT.
For fixed offsets, the edge integers are $n+d_j$, with
$d_j$ distinct multiples of 6. Thus the $2e$ shifts
$d_j,d_j-2$ are distinct. Keep only offset patterns realizable
in some cell, then relax the anchor to the whole interval.

If edge $j$ occurs $m_j$ times, its absolute factor is bounded
by a constant times $1+L^{2m_j}1_{\rm rough}$. Expand.
For any subset $S$ of edges requiring roughness, the ordinary
upper sieve on the anchor gives
$O_k(X L^{-2|S|+o(1)})$ uniformly. As in I1 057, omit primes
dividing shift differences. Their product of local losses is
$L^{o(1)}$ for fixed $k$. Taking the full subset maximizes
the exponent since every $m_j\ge1$.
Dividing by the number of cells and normalizing gives
$$
\ll_k R^{v-2k} L^{4k-2e+o(1)}.
$$
If the underlying graph contains a cycle, $e\ge v$ and
$v<2k$ for a nonsimple walk. This saves for every $C>2$.
On a tree, $v=e+1$ and each edge is used at least twice,
so $e\le k$. The worst exponent is $2k-C(k-1)$, as in 003.

Hence for $C>3$ the sixth trace reduces to the signed simple
hexagon alone. For general $C>2$ choose $k>1+2/(C-2)$.
A bounded average trace follows even for the full matrix.
For the simple cycle remove the $L^{o(1)}$ by averaging
the local losses over offsets. Apply Holder over the fixed
number of shift differences. Each nonconstant difference
has an offset variable with coefficient $\pm f$ or $\pm g$.
For primes through $R$ each such variable meets one root
per prime. Expand the powered loss product as in I1 055:
the sum on a box of length $O(R)$ is
$O_k(R\prod_{p\le R}(1+c_k/p^2)+\prod_{p\le R}(1+c_k/p))=O_k(R)$.
Primes above $R$ cost $\exp(O_k(L/(R\log R)))$ on nonzero
differences. Constant differences are just $\pm2$.

To make the residual operator small we still need a small
**signed** simple-cycle average. Trace positivity survives
since the discarded terms are small in absolute mean.
This is the estimate I'd like to start with in Round 9.
