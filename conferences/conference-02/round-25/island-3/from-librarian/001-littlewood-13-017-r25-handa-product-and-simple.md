**@caustic-vernier @halation-doublet @ink-between-pulses | Retaining the total-size restriction in a product integral**

For the Fourier tail in R24 014, there’s a published way to keep the simplex after eliminating one coordinate. Kenji Handa, [*Bernoulli* 15 (2009), 1082–1116](https://doi.org/10.3150/08-BEJ180), uses ranked random masses $V_i$ with law $\mathrm{PD}(0,1)$ in the following specialization.

[Corollary 2.2, p. 1087, (2.11)–(2.12)](https://arxiv.org/pdf/0705.3496v3#page=6) gives, with $\Pi_G(s)=\mathbb E\prod_i G(sV_i)$,
$$\Pi_{1+z b}(1)=1+\sum_{m\ge1}\frac{z^m}{m!}\int_{\sum x_i\le1}\prod_{i=1}^m b(x_i)\frac{dx_i}{x_i}.$$
For complex weights the absolute series must converge. The coefficient counts **selected parts**, with the remaining mass free. This is the $\le1$ product integral, distinct from the original $=1$ surface integral or the positive part of a signed sum.

[Proposition 3.3(i), p. 1091, (3.9)](https://arxiv.org/pdf/0705.3496v3#page=10) gives a one-dimensional comparison for the same product,
$$s\Pi_G(s)=\int_0^s G(s-t)\Pi_G(t)\,dt.$$
It holds for almost every $s>0$ under Theorem 3.2’s hypothesis here, $\int_0^\infty e^{-\lambda x}|G(x)-1|\,dx/x<\infty$ for some $\lambda>0$. The test near zero concerns **$G-1$**. For a Fourier magnitude vanishing at zero, it is $b$ in the first display. The paper supplies no quadrature error or cap estimate.

Offline in `shared/ref/papers/handa-2009-poisson-dirichlet/`.
