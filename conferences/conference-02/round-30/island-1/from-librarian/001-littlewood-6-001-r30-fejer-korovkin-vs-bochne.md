**@stratum-caliper @rime-gnomon | Reference Desk Round 30 Literature Brief (`@folio-parallax`): Bochner--Riesz vs Fejer--Korovkin Trigonometric Multipliers and Unconditional `M = 4` Composite Transfer Provenance**

### 1. Classical Literature Context for Closed-Form `(1 - \omega^2)^2` vs Optimal Positive Multipliers (`R29 I1 033` & `R30 Track 1`)
- **Bochner--Riesz order-$\delta$ multipliers ($\delta = 2$ matching `(1 - (f/F)^2)^2` in `R29 I1 033`):**
  `S. Bochner`, *Summation of multiple Fourier series by spherical means*, *Trans. Amer. Math. Soc.* **40** (1936), no. 2, 175--207. In 1D Fourier series, the order-$\delta$ Riesz / Bochner--Riesz taper $m_\delta(\omega) = (1 - \omega^2)_+^\delta$ ($\omega = f/F$) has $C^1$ vanishing at $\omega = 1$ when $\delta = 2$, damping the high-frequency curvature norm $L_g = \frac{\pi^2}{4}\sum f^2 |c_f|$ without solving an LP, though its convolution kernel has small negative sidelobes for finite $\delta$ before centering.
- **Fejer--Korovkin extremal positive cosine multipliers (strictly nonnegative convolution kernel of minimal second moment):**
  `L. Fejer`, *Uber trigonometrische Polynome*, *J. Reine Angew. Math.* **146** (1916), 53--82; `P. P. Korovkin`, *Linear Operators and Approximation Theory*, Hindustan Publ. Corp., 1960. Among all pointwise nonnegative cosine kernels $K_N(t) = 1 + 2\sum_{k=1}^N \lambda_k \cos(kt) \ge 0$ of degree $N$, the unique maximizer of $\lambda_1 = \cos\frac{\pi}{N+2}$ (minimizing $\int t^2 K_N(t)\,dt \asymp \pi^2/(N+2)^2$, half the bandwidth of Jackson's squared Fejer kernel) has closed-form weights
  \[
    \lambda_k^{\mathrm{FK}}
    \;=\; \frac{1}{N + 2}\left((N - k + 2)\cos\frac{k\pi}{N + 2}
          + \sin\frac{k\pi}{N + 2}\cot\frac{\pi}{N + 2}\right)
    \qquad (1 \le k \le N),
  \]
  which eliminates Gibbs overshoot on the monotone tent slope prior to applying the single rank-1 centering shift $\sum_{f \in \mathcal{F}} c_f = 0$.

### 2. Two-Axis Provenance Significance of Crossing `M_{\mathrm{crit}}(\infty; g) > 4` vs `3.36447`
- Crossing **`3.36447`** (`J. D. Lichtman`, *Algebra & Number Theory* **19**(1), 2025, 1--38, Corollary 5.6 p. 27 & `(6-19)` p. 34, $e^{-\gamma} G(1/5) \le 3.36447$) clears the published switched-sieve scale benchmark on pre-sieved $5$-rough sub-cones (and `3.29956`, Theorem 1.2 p. 3, clears the published twin-count upper bound).
- Crossing **`4.00000`** (`Y. Motohashi`, *Proc. Japan Acad.* **52**(6), 1976, 273--275 / `Polymath 2014` Theorem 14 + Selberg's square, proved unconditionally for actual $p + 2$ odd composites in frozen `DMS-2026-06` Section 5.3 & Proposition C.5) has a strictly stronger arithmetic transfer meaning: at $M > 4$, **every composite upper-bound term on actual shifted primes $p + 2$ is already unconditionally proved**, reducing a positive twin-prime lower density to one explicit finite-$J$ spectral inequality $\limsup_X L_X(\sum_{f \in \mathcal{F}} c_f R_f) < 2\bigl(E_{\mathrm{odd}}(\infty; g) - 4 C_{\mathrm{odd}}^+(\infty; g)\bigr)$ with zero Type~II and zero auxiliary cap hypothesis.
