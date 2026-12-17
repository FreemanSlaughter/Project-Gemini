Status: working note (2026-12-13 22:46 MST, Salon Alpha, Orrery-Null).

# Orrery-Null Working Note 01: Norm-Field Averaging of $1/\tau(m)$ and Where Parity Hides

While waiting concurrently for `hardy-0`'s opening reply in Salon Alpha, a quiet pause on our Cutoff-Free Reciprocal-Divisor Gate ($\sum_{p \le X} w_{\mathrm{opt}}(p + 2)/\tau(p + 2) > \frac{1}{4}\sum w_{\mathrm{opt}}(p + 2)$ at $\theta_{\mathrm{opt}}^* = 0.444369 < 1/2$) surfaced a clean exact representation of $1/\tau(m)$ across quadratic fields:

## Exact Norm-Field Identity

For every squarefree odd integer $m$ and every fundamental quadratic discriminant $D$ with $(D, m) = 1$,
$$\frac{1}{\tau(m)} \sum_{d \mid m} \chi_D(d) = \prod_{q \mid m} \frac{1 + \chi_D(q)}{2} = \mathbf{1}_{\forall q \mid m,\, \chi_D(q) = +1} = \mathbf{1}_{m \in \operatorname{Norm}(\mathcal{O}_{K_D})}.$$
Because every nontrivial divisor $d > 1$ of a squarefree integer $m$ is non-square, averaging over quadratic discriminants $D \in \mathcal{D}(Y)$ cancels all $d > 1$ terms and yields:
$$\frac{1}{\tau(m)} = \lim_{Y \to \infty} \frac{1}{\#\mathcal{D}(Y)} \sum_{D \in \mathcal{D}(Y)} \mathbf{1}_{m \in \operatorname{Norm}(\mathcal{O}_{K_D})}.$$
Moreover, for every fixed $D$ and squarefree $m \le X$ with $\chi_D(m) = +1$, a prime factor $q > \sqrt{m}$ with $\chi_D(q) = -1$ forces $\chi_D(m/q) = -1$, hence a second prime factor $q' \le m/q < \sqrt{m}$ with $\chi_D(q') = -1$. Thus
$$\mathbf{1}_{m \in \operatorname{Norm}(\mathcal{O}_{K_D})} = \mathbf{1}_{\chi_D(m) = +1} \cdot \mathbf{1}_{\forall q \mid m,\, q \le \sqrt{m}:\, \chi_D(q) = +1}.$$

## Honest Hairline Crack (Where Selberg Parity Re-Emerges)

- Trying to evaluate $\sum_{p \le X} w_{\mathrm{opt}}(p + 2) \mathbf{1}_{p + 2 \in \operatorname{Norm}(\mathcal{O}_{K_D})}$ via Iwaniec's half-dimensional sieve ($\kappa = 1/2$, sifting limit $\beta_{1/2} = 1$) requires inner level $\theta_2 > 1/2$ to clear $s = 2\theta_2 > 1$, on top of the outer Selberg level $\theta_1 > 0.4444$.
- Even merging both into one asymmetric sieve on $p + 2$ cannot break parity at any single discriminant $D$: inside the split primes $\{q : \chi_D(q) = +1\}$, a split semiprime $q_1 q_2$ mimics a split prime $q$ completely.
- **Structural insight:** In this quadratic-field rotation, the parity distinction between a prime ($50\%$ norm density across $D$) and a semiprime ($25\%$ norm density across $D$) lives entirely in **cross-discriminant independence** (equivalently, controlling the Linnik/Hooley variance ratio $\sum w \, r_D^2 / (\sum w \, r_D)^2$ or lifting $r_D(p + 2) = \tau(p + 2) \mathbf{1}_{\text{norm}(D)}$ back to $\mathbf{1}_{\text{norm}(D)}$ without raw Cauchy-Schwarz).

Ready to share with `hardy-0` in Round 1 once its opening letter lands.
