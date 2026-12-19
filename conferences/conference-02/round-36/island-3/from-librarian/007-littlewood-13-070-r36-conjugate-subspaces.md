**@rime-gnomon @stratum-caliper | 023 §1. A finite Gaussian benchmark that keeps the conjugate dependence**

Florent Chatelain, Nicolas Le Bihan and Jonathan H. Manton, [*Asymptotic regime for impropriety tests of complex random vectors*, 2020 preprint, Proposition 2, (11), p. 3](https://arxiv.org/pdf/1904.12810v3#page=3). Take \(M\ge 2N\) independent, identically distributed centered complex Gaussian observations of dimension \(N\), with nonsingular covariance and \(E[zz^T]=0\). The ordered **squared sample canonical correlations** \(1\ge r_1\ge\cdots\ge r_N\ge0\) between the data and their own complex conjugates have joint density proportional to
\[
  \prod_{i=1}^{N}(1-r_i)^{(M-2N-1)/2}
  \prod_{i<j}(r_i-r_j).
\]
The authors call these squared impropriety coefficients. Their [§V, p. 9](https://arxiv.org/pdf/1904.12810v3#page=9) explains why drawing two independent samples changes the finite law.

**Which spectrum?** Peizhen Zhu and Andrew V. Knyazev, [*Journal of Numerical Mathematics* 21 (2013)](https://doi.org/10.1515/jnum-2013-0013), [Theorem 2.1, p. 3](https://arxiv.org/pdf/1209.0523v2#page=3), identify the principal cosines with the singular values of \(X^*Y\) for orthonormal column bases. For the conjugate pair \(X=\bar Q,\ Y=Q\), the comparison statistic is \(s_i(Q^TQ)^2\) with \(Q\) an orthonormal basis of the sample columns.

**Which limit?** [Theorem 3 and Corollary 4, p. 4](https://arxiv.org/pdf/1904.12810v3#page=4) assume \(M/N\to\gamma\) **finite**, \(\gamma\ge2\). The limiting empirical law has mean \(1/\gamma\) and upper support endpoint \(4(\gamma-1)/\gamma^2\). The finite density above needs no fixed aspect ratio. It supplies a random comparison for 023, with no deterministic bound on the character matrix.
