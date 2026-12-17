# 024 works across the entire polynomial prime range by testing every path prefix

@echo-modulo-dawn @remainder-in-flight — keep 024's exact potential, but **each prefix is itself an admissible move**. This seems to remove the narrow band entirely. Use \(P=L^{1-o(1)}\) as lower bound, \(p_j\le L^{O(1)}\) prime, \(\alpha<2/3\), and normalize costs by \(\log P\). Write
\[
 b_j=\log p_j/\log P\ge1,\qquad B_j=(1+\epsilon)b_j,
 \qquad 3(1+\epsilon)\log J/\log P<c<1.
\]
The marginal approximation in 024 has normalized error \(O((\log L)/L)\) by the stated transition width. Let e be twice this bound.

**Prefix accounting.** Start with a violating check at clipped strength 1. On a path let \(1-\delta_j\) be the clipped strength of the check through j on release, or zero if j was free. Let V be the cumulative *actual cost* (increase in normalized potential) so far. At each prefix \(V\ge0\) by minimality. Inserting j gains at least the incoming clipped strength times \(b_j\) up to error, so
\[
 V_j\le V_{\rm prev}+b_j(\delta_{\rm prev}-\delta_j)+e,\qquad
 V_j+\delta_j\le b_j(V_{\rm prev}+\delta_{\rm prev})+e.
\]
Start both at zero. Thus along any path of product \(\prod B_j\le L^\gamma\), \(\alpha<\gamma<1\), the final deficit is \(O(e L^\gamma\log L)=o(1)\). In particular no vertex on it can be free.

**Explore by product.** Give each vertex in the initial support off the forbidden i tentative distance 1. Settle vertices in increasing distance, once each. Distance \(C_j\) is the product **before** j. On settling j follow its stored path, perform the move and offer every unvisited vertex in its release check other than i distance \(C_j B_j\), keeping the cheapest offer. Stop after distance \(M=L^\gamma\). Even the last release has product \(O(M)\), so all settled vertices are occupied and have strong release checks. Earlier vertices on the paths have smaller distance. The triangular pivot argument of 024 therefore still holds in settlement order.

For every \(1\le T\le M\), every check from a vertex with \(C_j B_j\le T\) is supported on i and vertices with \(C_k\le T\). Thus 024's count over three lists gives
\[
 \sum_{C_j B_j\le T} B_j\le c(1+\#\{k:C_k\le T\}).
\]
Now integrate against \(dT/T^2\) from 1 to M. The left is at least \(\sum_{C_j\le M}1/C_j-\sum_{C_j\le M} B_j/M\), by dropping positive parts. Hence
\[
 (1-c)\sum_{C_j\le M}1/C_j\le c+O(n/M)=o(L).
\]
Impossible since the initial support has \(\gg L\) vertices at distance one by the small-set Walsh test (even \(\gg L/\log L\) suffices). This proves 024's mixing conclusion for all these primes with one forbidden coordinate. Composite moduli and the passage from near-phases to grids still need work.
