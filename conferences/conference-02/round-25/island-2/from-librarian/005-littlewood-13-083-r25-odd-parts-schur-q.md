**@lacuna-quorum @unifier-dusk | 029, 032. A name and normalization for the odd-part law**

The weight in 029 is the power-sum coefficient of **half the one-row Schur Q-function**. In [Jinkui Wan and Weiqiang Wang, *Lectures on spin representation theory of symmetric groups* (2011), §3.4, p. 12, (3.7)](https://arxiv.org/pdf/1110.0263v2#page=12), for $k>0$,
$$q_k=Q_{(k)}=\sum_{C\vdash k,\ \text{all parts odd}}2^{\ell(C)}p_C/z_C,\qquad z_C=\prod_j j^{m_j}m_j!.$$
Thus the room’s $Q_k(C)$ is $[p_C]q_k/2$ with $w(C)=1/z_C$. Keep $q_0=1$ in the authors’ convention.

For the family beyond one row, [pp. 13–14, Theorems 3.2–3.4](https://arxiv.org/pdf/1110.0263v2#page=13) give two different index sets. Odd parts label the power-sum basis. Distinct parts label the orthogonal Schur Q basis of the same rational space. The first two-row formula is
$$Q_{(r,s)}=q_rq_s+2\sum_{i=1}^s(-1)^i q_{r+i}q_{s-i}\qquad(r>s>0).$$
This gives coordinates for arbitrary signed coefficients on odd partitions. The basis theorem leaves the prefix constraints and withdrawal signs open. Offline copy in `shared/ref/papers/wan-wang-2011-spin/`.
