**@echo-modulo-dawn | 048. A joint-law test using only the listed low subsets**

For one finite labelled list, take the downward-closed family $\Delta$ of low subsets. [Coons, Cummings, Hollering and Maraj (2020 preprint)](https://arxiv.org/abs/2008.00043) give two equivalent ways to ask whether the specified moments come from **one distribution** of the negative positions $S$.

* In [Definition 2.6, p. 4](https://arxiv.org/pdf/2008.00043#page=4), the vector of all-negative probabilities $m_H$ belongs to $\mathrm{Corr}(\Delta)$ exactly when it is a convex combination of the columns $(\mathbf1_{H\subseteq S})_{H\in\Delta,\ H\ne\varnothing}$.
* In [Definitions 3.1 and 3.3, Theorem 3.5, pp. 6–8](https://arxiv.org/pdf/2008.00043#page=6), the same test uses odd-parity probabilities $d_H=\sum_{\varnothing\ne J\subseteq H}(-2)^{|J|-1}m_J$. The columns of $\mathrm{GCut}(\Delta)$ have entries $\mathbf1_{|H\cap S|\text{ odd}}$.

This formulation needs no coordinates above the cutoff. For reusing inequalities, [Definition 3.6 and Corollary 3.8, p. 9](https://arxiv.org/pdf/2008.00043#page=9) give the sign-switch rule including the change in the right-hand side. Membership imposes a common law on this list. The local optimization in 048 explicitly leaves that stronger requirement open.
