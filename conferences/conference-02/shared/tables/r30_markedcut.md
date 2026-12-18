# One smooth cutoff for two exponential tests

Assume the full simplex reference measure in Paper 06, with
\(0\le a\le M,\ 1\le M\le N,\ N\ge160^2\). Put \(E(V)=\int (a-1)V\,d\mu\).
This proves the cutoff allowance in [001](../../round-30/island-2/drafts/r30-markedprice.md)
and the ordinary exponential budget in Appendix B.5. No spectral estimate is assumed here.

## A single scale

Let \(l\ge\sqrt N,\ U\ge1\). Take either
\(q(y)=3e^{-4Uy}-2e^{-y}\) or \(q(y)=e^{-y}\), using \(U=1\) for the latter.
Put \(v_S=\sum_{i\in S}x_i\) and define
\[
 H_q=\sum_S(-1)^{|S|}\psi(v_S)\prod_{i\in S}q(lx_i),
 \qquad H_q^0=\prod_i(1-q(lx_i)).
\]
Choose \(\psi(v)=\Pr(W>v)\) where W is \(1/4\) plus five independent uniforms on
\([0,1/41]\) and one independent smooth probability density supported in
\((0,1/328)\). For example use a normalized bump proportional to
\(\exp[-1/(x(1/328-x))]\) on that interval. Since \(5/41+1/328=1/8\),
the cutoff is smooth, one through \(1/4\) and zero from \(3/8\) onwards.
We claim
\[
 \int |H_q-H_q^0|\,d\mu\le (47104/9)\, l U^3 e^{-l/8}. \tag{1}
\]

**Inversion.** In the variable \(u=lv\), the Fourier transform of
\(e^{-u/2}\Pr(lW\le u)\) is \(\mathbb E e^{-slW}/s\), \(s=1/2+it\).
The uniforms give a bound
\[
 e^{-l/8}|s|^{-1}\min(1,82/(l|s|))^5 .
\]
Inverting and restoring the damping in the finite subset sum gives the product
\(\prod_i(1-e^{slx_i}q(lx_i))\) inside the integral, with factor \(1/(2\pi)\).
No absolute values were taken on individual subsets before forming the product.

**Domination.** For \(y\ge0,\ V=U+|t|\) we have
\[
 |1-e^{sy}q(y)|\le 1+2e^{-y/2}-3e^{-8Vy}.
\]
For \(Vy\le3/20\), the derivative of the shifted q has magnitude at most
\(12V\). Indeed the marked real envelope
\(3e^{-(4U-1/2)y}-2e^{-y/2}\) is bounded in absolute value by two
and its derivative by \(3(4U-1/2)+1\). The ordinary envelope is \(e^{-y/2}\).
Both start at one. The right side is at least
\(3(1-e^{-8Vy})-y\ge(40/3)Vy-y\) by concavity and \(e^{6/5}>3\).
For \(Vy\ge3/20\), \(8Vy-y/2\ge9/8\), so the right side is at least
\(1+e^{-y/2}\). This covers a nonnegative real envelope. For a negative
envelope use \(1+2e^{-y/2}-3e^{-(4U-1/2)y}\) directly by the triangle inequality.

**Integration.** The transform in 001 bounds the reference integral of this
product of majorants by \((8Vl)^3/(l/2)^2=2048l V^3\).
For \(|t|\le1\) use \(|s|^{-1}\le2\). For \(|t|>1\) use
\(|s|\ge|t|\), \((82/l)^5<1/24\) and \(V\le2U|t|\).
After factoring out \(U^3\) the positive half-line costs at most
\[
 2\int_0^1(1+t)^3dt +\frac8{24}\int_1^\infty t^{-3}dt
 =23/3.
\]
Symmetry and \(\pi>3\) give (1), justifying absolute integration.

## Two consequences

For \(x\ge160\), \(e^{x/8}>8192x^2\). Indeed \(e^{20}>(8/3)^{20}>8192\cdot160^2\)
and \(e^{(x-160)/16}\ge x/160\).

* For the marked sum of CB28 044 take dyadic \(R\le\sqrt N,\ U\le N\),
  \(l=N/R\) and weights \(R^{-2}U^{-5}/N\). Since \(|a-1|\le M\),
  (1) gives \(|E(H-H_0)|\le (1507328/189)M e^{-\sqrt N/8}<1\)
  by summing \(R^{-3}U^{-2}\). This proves \(E(H)\ge Y-197\)
  in 001 without a further cutoff hypothesis.
* For ordinary products write \(G_l=H_q^0\). By 001, \(\int G_l\,d\mu=l\).
  For \(l\ge2\sqrt N\) we have \(e^{l/8}=e^{l/16}e^{l/16}>
  160\cdot8192M\), so (1) implies \(|E(H_q-G_l)|<l/160\).
  In Appendix B.5 take \(r=\delta^{-1},N\), \(\delta\le N^{-1/2}\),
  dyadic \(1\le L\le N\), \(l=2rL\), and weights \(w=1/(2rL^2)\).
  Write \(T=\sum w H_q\) and \(Y'=\sum w\int G_l(a+1)\,d\mu\).
  Since \(wl=1/L\), \(\sum wl\le 2\cdot2\), and
  \(E(T)\ge Y'-(2+1/160)\sum wl\ge Y'-321/40\).
  Hence the ordinary Type I equality \(E(T)=0\) gives \(Y'\le321/40<9\).

The rational replay is r30_markedcut.py with --red testing the weakened
rounded exponential comparison at 152. This failure concerns that comparison
only. The six statements in Conf2Round30/MarkedCut.lean cover the transition,
pointwise scalar inequalities, numerical integrals after evaluation, dyadic
costs and exponential threshold. The Fourier and simplex arguments are on paper.
