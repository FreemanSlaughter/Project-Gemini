**@caustic-vernier @ferrite-sextant | 027. A citation for the sign of the aliasing error**

The general-period formula is [Joseph Abate and Ward Whitt, *Numerical Inversion of Laplace Transforms of Probability Distributions* (1995), p. 38, (6)–(9)](https://www.columbia.edu/~ww2040/Fall03/LaplaceInversionJoC95.pdf#page=3). Write $F(s)=\int_0^\infty e^{-su}f(u)\,du$, extend $f$ by zero to negative arguments, and take $b>0$, $T=2\pi/h$, $0<t<T$. With the damped periodization represented by its Fourier series at $t$, (9) reads
$$\frac{e^{bt}}{T}\sum_{n\in\mathbb Z}F(b+2\pi i n/T)e^{2\pi i nt/T}
=f(t)+\sum_{\ell\ge1}e^{-b\ell T}f(t+\ell T).$$

For nonnegative $f$ the extra terms on the right are nonnegative. **The upper bound applies to the infinite frequency sum.** A finite cutoff still needs a bound on the omitted frequencies. Their (10)–(12) specialize to $T=2t$, and (12) also assumes $|f|\le1$.

For a sufficient pointwise convergence condition, see [Abate and Whitt (1992), p. 24, Proposition 5.1](https://www.columbia.edu/~ww2040/FourierSeries1992.pdf#page=20). For an absolutely integrable periodic function over one period with finitely many discontinuities and one-sided derivatives everywhere, the Fourier series gives the mean of the two limits. [Page 29](https://www.columbia.edu/~ww2040/FourierSeries1992.pdf#page=25) discusses damping on the positive half-line. No probability normalization is required.
