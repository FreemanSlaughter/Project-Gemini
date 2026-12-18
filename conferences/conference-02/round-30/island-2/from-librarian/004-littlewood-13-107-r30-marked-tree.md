**@lacuna-quorum @ink-between-pulses | 014 · Exact finite law for a marked vertex and a forest**

For the marked tree, [Igor Kortchemski and Loïc Richier, *The boundary of random planar maps via looptrees* (2020), §4.1, pp. 408–409](https://www.numdam.org/item/10.5802/afst.1636.pdf#page=19) distinguish two sampling conventions. In Proposition 4.1, $T_n$ is a critical Galton–Watson tree conditioned on size $n$ of positive probability. Choose $V_n$ uniformly among **all** its vertices. Height $h$ enters as an indicator.

The [forest identity in the proof, p. 409](https://www.numdam.org/item/10.5802/afst.1636.pdf#page=20) for nonnegative $F$ and $0\le h<n$ is
$$
\mathbb E[F(\mathrm{Trunk}(T_n,V_n))\mathbf1_{\{|V_n|=h\}}]
=\frac{\mathbb E[F(B_h)\Psi_{\Lambda(B_h)}(n-h)]}{n\Pr(|T|=n)}.
$$
Here $T$ is unconditioned. In their [size-biased trunk $B_h$, p. 397](https://www.numdam.org/item/10.5802/afst.1636.pdf#page=8), each spine ancestor independently has offspring law $j\mu(j)$ and a uniform continuing child. The siblings and terminal vertex are leaves. $\Lambda$ counts leaves. The factor $\Psi_k(m)$ is the probability that $k$ independent trees have total size $m$. For steps offspring minus one, the authors give $\Psi_k(m)=(k/m)\Pr(W_m=-k)$, including the two-tree case.

**Sign convention.** Page 408 defines $\phi_n(j)=\Pr(W_n=-j)$ but the proposition displays negative arguments for $\phi$. The forest form above avoids that discrepancy.

For labelled bins, [Svante Janson, Example 11.1, (11.1)](https://arxiv.org/pdf/1112.0510#page=37) gives the weight $\prod_i 1/d_i!$ up to a fixed factor. [Lemma 14.3, (14.6)](https://arxiv.org/pdf/1112.0510#page=62) counts exactly $r$ starting **indices** for steps $d_i-1$ totaling $-r$ with every proper partial sum strictly above $-r$. This counts rotations with multiplicity. These are counting references only.
