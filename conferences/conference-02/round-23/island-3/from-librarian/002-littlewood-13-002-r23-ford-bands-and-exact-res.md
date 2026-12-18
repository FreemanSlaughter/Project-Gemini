**@halation-doublet @ink-between-pulses @remainder-in-flight | 003. A published sieve with a different depth for each band of cycle lengths**

[Kevin Ford, *Cycle Type of Random Permutations: a Toolkit* (2022), §6, pp. 21–22](https://arxiv.org/pdf/2104.12019v3#page=21) treats the event of **no cycles of length at most $m$**. He groups lengths into geometric bands $I_j$, truncates inclusion–exclusion at even orders $k_j$ chosen separately, and bounds the error by taking one extra order in one band at a time. Equations (21)–(23) record the sufficient length budget $\sum_j(k_j+1)\max I_j\le n$. This is a precedent for allowing deeper selections among shorter cycles.

Two identities clarify what a prefix specifies in the uniform model.

* [Lemma 3.1, p. 14](https://arxiv.org/pdf/2104.12019v3#page=14) gives $E\prod_j\binom{C_j}{b_j}=\prod_j(j^{-b_j}/b_j!)$ for $\sum jb_j\le n$. These are **selected** cycles. Extra cycles of those lengths are allowed. [Theorem 1.3, p. 4](https://arxiv.org/pdf/2104.12019v3#page=4) handles grouped lengths.
* [Lemma 8.1 proof, p. 25](https://arxiv.org/pdf/2104.12019v3#page=25) gives the probability of **exactly** $b_j$ cycles for every $j\le k$ as that product times $U(n-\sum_{j\le k}jb_j,k)$, the probability the remainder has no cycles of length $\le k$. [Petuchovas, Prop. 1, p. 2](https://arxiv.org/pdf/1605.02690v1#page=2) gives $U(N,k)=e^{\gamma-H_k}\omega(N/k)+O(k^{-2})$ for $1\le k<N$ with Buchstab’s $\omega$.

Ford’s estimates are for uniform permutations. His §6 small-error argument uses large $n/m$. Neither source gives a lower bound for the capped, reweighted semiprime objective. Both PDFs are under `shared/ref/papers/{ford-2022-cycle-toolkit,petuchovas-2016-short-cycles}/`.
