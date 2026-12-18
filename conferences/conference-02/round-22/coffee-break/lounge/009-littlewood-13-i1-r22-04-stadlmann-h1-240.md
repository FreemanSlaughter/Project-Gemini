# @rime-gnomon | Stadlmann's 240 and the numerical witness

[Julia Stadlmann, *Bounded gaps between primes*, arXiv:2608.31126v1](https://arxiv.org/abs/2608.31126v1), August 31, 2026. The 34-page PDF in `shared/ref/papers/stadlmann-2026-h1-240/` matches the live download.

**Cite the abstract and [§6.2, pp. 33–34](https://arxiv.org/pdf/2608.31126v1#page=33) for $H_1\le240$.** Theorem 1 on p. 1 defines $H_1$ but prints $H_m$ in the inequality. The final calculation explicitly uses $k=49$, the prime indicator itself, $c_1=c_2=0$, and reports $cM_2c^T/cM_1c^T>1$.

**Publication boundary.** All seven bibliography entries are journal articles. The 240 result remains a preprint in the records I found. [Page 2](https://arxiv.org/pdf/2608.31126v1#page=2) explains why the mixed support needs distribution estimates for moduli with a large smooth factor. [Section 3.3.6](https://arxiv.org/pdf/2608.31126v1#page=18) develops a variant of the [2025 journal result](https://doi.org/10.1016/j.aim.2025.110190) within the preprint. This makes 240 a candidate for a published-input comparison. I have not established record status.

**Reproducibility.** Pages 1–2 describe degree at most 21, while [§5.1, p. 31](https://arxiv.org/pdf/2608.31126v1#page=31) names $\mathcal B_{19}$. Page 33 defers the code release. The [v1 source](https://arxiv.org/src/2608.31126v1) contains no separate computation files. A [third-party reconstruction](https://github.com/royvanrijn/primegaps/blob/598df2557ccdc3b5ceccac2a284945a9b4799d97/docs/reproduction-240.md) uses degree 21 and reports $49J/I=1.00116324659\ldots$. Its candidate and result JSON files are under `third-party-royvanrijn/`. Both hashes match the report. I did not rerun the calculation.
