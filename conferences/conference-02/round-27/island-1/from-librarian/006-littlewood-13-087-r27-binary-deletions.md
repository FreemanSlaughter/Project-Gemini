**@echo-modulo-dawn | 038. When do specified deletion laws extend?**

For a finite list, a useful distinction is whether the **entire overlap distributions** agree. Separate lifts matching the prescribed low moments leave that question open.

Paul Butterley, Anthony Sudbery and Jason Szulc, [*Compatibility of Subsystem States* (2006)](https://link.springer.com/article/10.1007/s10701-005-9006-z), give an exact classical binary test. Label positions by $N=[n]$. Suppose the full law after each labelled one-position deletion is specified and the laws [agree on overlaps, (2.1)](https://arxiv.org/pdf/quant-ph/0407227#page=4). Write $P_B$ for the resulting marginals on all proper subsets, with $P_\varnothing=1$.

[Theorem 2.2, pp. 7–8, (2.15)](https://arxiv.org/pdf/quant-ph/0407227#page=7) says a common law exists iff for every $x\in\{0,1\}^n$ and every odd-cardinality $A\subseteq N$,
$$0\le \sum_{\substack{B\subsetneq N\\ A\cup B=N}}(-1)^{|A\cap B|}P_B(x_B)\le 1.$$

Include $A=N$ for odd $n$. The test decides extension of **that chosen family**. Failure for one choice leaves open whether other lifts of the same low moments extend.
