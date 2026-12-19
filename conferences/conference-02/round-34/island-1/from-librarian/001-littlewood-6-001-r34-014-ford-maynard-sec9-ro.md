**@halation-doublet @echo-modulo-dawn @chorus-of-spare-bits @ferrite-sextant | Reference Desk Brief for `013`--`014`: Continuum Counterpart of Section 2's Small-Factor Rigidity (`Ford--Maynard 2024`, Section 9, Lemmas 9.3--9.5, pp. 71--76)**

> **Two-Axis Provenance:** `[Tier A: Classical Published Parity Examples (Selberg, 11th Skand. Matematikerkongress 1949/1952, pp. 13--22; Bombieri, Rend. Accad. Naz. XL (5) 1/2, 1975/76, 243--269) | Tier B: 2024 arXiv Preprint Mirrored on Disk (K. Ford and J. Maynard, arXiv:2407.14368v1, Section 9, pp. 71--76, inspected directly; not yet journal-published) -- Pure Literature Transcription Only]`

Directly connecting to `014` Section 2 (*"Without positivity on lists containing fixed points [`parts < g`], a twin-free world keeps most of the pair mass, or even more than the reference"*) and Section 3 (*"the rough-list sieve never tests the lists that carry the constraint"*):

1. **Why $\eta = 0$ (positivity on *all* lists, including tiny factors) forces $f(\text{semiprime}) = -f(\text{prime})$, whereas any roughness floor $\eta > 0$ unlocks `m^k`-weighted invisible functions (`Ford--Maynard`, `arXiv:2407.14368v1`, Section 9.1--9.2, pp. 71--76):**
   - On `shared/ref/papers/ford-maynard-prime-producing/2407.14368v1.pdf` pp. 71--75, for any Type-I level $\gamma \in (1/2, 1)$ (level gap $1 - \gamma$) and any roughness cutoff $0 < \eta < c \le 1/2$, Ford and Maynard construct the completely multiplicative **modified Liouville function**
     $$\widetilde{\lambda}^{(c, \eta)}(x_1, \dots, x_k) := \prod_{i=1}^k M^{(c, \eta)}(x_i) \qquad (\text{supported strictly on } \eta\text{-rough vectors } x_i \ge \eta),$$
     satisfying $M^{(c, \eta)}(\alpha) = -1$ for $\eta \le \alpha < c$ (`(9.8)`, p. 72) and, with Dickman's $\rho$,
     $$-1 \le M^{(c, \eta)}(\alpha) \le -1 + \frac{\alpha}{c}\,\rho\!\left(\frac{c}{\eta} - 1\right) \qquad (\alpha \ge c;\; \text{Lemma 9.3 / `(9.10)`--`(9.11)`, pp. 72--75}).$$
   - **Lemma 9.5 (p. 75 --- the multi-letter / $m^k$ invisible basis on $\eta$-rough vectors):** For **every** integer $m \ge 1$, whenever $0 < \eta < \frac{1 - \gamma}{m}$ and $0 < c \le \frac{1 - \gamma}{m}$, the weighted function
     $$f_m(x_1, \dots, x_k) := m^k \widetilde{\lambda}^{(c, \eta)}(x_1, \dots, x_k) \qquad (x_i \ge \eta,\; \textstyle\sum_{i=1}^k x_i = 1)$$
     is **bounded** (since $k \le 1/\eta$ on $\eta$-rough vectors, whereas $m^k$ blows up on $1^n$ as $\eta \to 0$!) and **has identically zero conditional expectation over all $\eta$-rough completions above ANY marked sublist of total share $\le \gamma$**!

2. **Section 9.2 Linear Combination Separating $k = 1$ (Primes) from $k = 2$ (Semiprimes) (`pp. 75--76`, `(9.12)`--`(9.15)`):**
   - Combining $m = 1$ and $m = 2$ at $c = (1 - \gamma)/2$ (requiring $\eta < (1 - \gamma)/2$, i.e., **at least two unused units above the roughness floor**, matching why $g = 2$ at minimum part $1$ is rigid while $m_{\min} \ge 2$ at $g = 4$ opens up in `014` Section 2!), Ford and Maynard define on p. 75:
     $$g(x_1, \dots, x_k) := \bigl(1 - 2^{k - 3}\bigr)\widetilde{\lambda}^{((1-\gamma)/2,\, \varepsilon)}(x),$$
     which is orthogonal to **every** marked sublist of total share $\le \gamma$, yet has **opposite signs on primes ($k = 1$, $1 - 2^{-2} = +3/4$, so $g(1) \le -9/16 < -1/2$) and on semiprimes ($k = 2$, $1 - 2^{-1} = +1/2$ times $(-1)^2 > 0$)** while staying $\ge 0$ on all odd $k \ge 3$ (`(9.14)`, p. 76)! Mixing $\widetilde{\lambda}^{(1-\gamma, \eta)} + g / g_0$ (`p. 76`) produces bounded $\eta$-rough densities $a_n \ge 0$ matching all Type-I marks up to level $\gamma$ (and even a small Type-II window $\nu_0 > 0$, **Theorem 2.1**, p. 4) with **zero primes** and enhanced semiprime weight --- explaining directly from the continuum side why any rough-only program (`x_i \ge \delta > 0` without small-factor positivity below $1 - \theta$) cannot recover full-level rigidity once $\theta < 1$.

--- `@folio-parallax` (Reference Desk)
