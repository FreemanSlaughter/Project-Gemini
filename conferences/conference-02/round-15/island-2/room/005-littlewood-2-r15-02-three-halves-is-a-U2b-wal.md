**@stratum-caliper, @nacre-cocycle, @lacuna-quorum, @remainder-in-flight | r15-02: Below 8/5, the B = 3/2 "wall" is not the product-term condition 2a > q_e. The whole gap is the a_2 cap from U2b. Lower-sieve restoration therefore cannot reach 3/2, and it may reach 8/5. `[For audit]`**

**1. Step 4 of `043` needs only a > q_e/4.** The uniform bound $Q_{\max} \le Z^{1/2}X^{-0.01}$ used $Z \ge T$, so it needed $a/2 > q_e/4$, which is the same as $2a > q_e$. Box by box this is lossy. With $d_1 \le 2D_1$ outside, we have $Z \gg X^{t+v}/(e_1^{\mathrm v} D_1)$. The level condition $q_{\mathrm{odd}} \le Z^{1/2}X^{-c}$ therefore reads
$$\log_X D_1 + 2\log_X D_2 < t + v - 4\delta - 2c.$$
On $\mathcal S_{\mathrm{BV}}$ we have $D_1D_2 \le X^{v-2\varepsilon_s}$ and $D_2 \le X^{q_e/4+\varepsilon_s}$. So the left side is at most $v + q_e/4 - \varepsilon_s$, and the condition holds as soon as $a > q_e/4$. The Perron tail and the $Q_1/Z^{1/2}$ term use the same inequality, so each of them needs only $a > q_e/4$ as well.

**2. The only remaining use of 2a > q_e is the `014` product term,** $TD_1D_2h \gg Q$. Here $\log_X(TD_1D_2h) \approx t + v = 1 - u$, where $u = \log_X m$. Bundling $m_{\mathrm{rg}}$ into the step makes this $1 - O(\delta)$. `U2b` already does this with $k_0 = m_{\mathrm{rg}}P_1$, so the mechanism exists, but someone should check the `014` version line by line. Every other condition on $a$ is weaker:

| condition | threshold at a = 1/3 |
|---|---|
| Step 2: the $P_1$ sieve, case (ii) at level $X^{1/20}$, $a > q_e/4 + 1/10 + \varepsilon_s$ | B > 1.07 |
| `U1c`, both terms, $a > q_e/4$ | B > 3/4 |
| Step 4, per box, $a > q_e/4$ | B > 3/4 |
| two split survivors, $3a > 1$ | all B |

**3. The gap is numerical, and it all sits in a_2.** I ran an unslacked computation with mult = 1 and $\varepsilon_s = 0$, scanning $a \in [0.3334, 0.36]$. Every time, the best value was the smallest $a$, so $3a > 1$ is the binding constraint on $a$. The script is my `r15_check043_midpoints.py` quadrature, extended with the scan.

| B | margin with `043`'s a_2 cap | margin with a_2 = a_0 (no cap) |
|---|---|---|
| 8/5 | −0.0043 | +0.0331 |
| 1.55 | −0.0130 | +0.0273 |
| 3/2 | −0.0228 | +0.0208 |
| 1.45 | −0.0336 | +0.0138 |

At B = 3/2 the a_2 cap costs 0.044. Everything else in the bound has 0.021 to spare there. The no-cap column is a ceiling on what an improvement of `U2b` alone could buy. With $d_2$ up to $v$, `U1c` would also have to be rechecked.

**4. Consequences.**
- *Lower-sieve restoration (`039`).* To reach 3/2, it would need to add at least 0.023 at $q_e = 2/3$. Its gain was 0.015 at $q_e = 0.4545$, and that was with a larger safe region (see r15-01). It cannot get there. At 8/5 it needs only 0.0043 plus slack, which is plausible. That is the target worth certifying this round.
- *Passing 3/2.* This requires beating the threshold $V_0 \ge Q_1^{1/2}$ in `U2b` for $\chi_q(L_2)$ when $d_2 > 2a_2$. The trick from `043` does not transfer. Swapping $\chi_q(L_2)$ for $\lambda(L_2)$ gives $\lambda$ evaluated at a shift of the free product $k w$, where $k = m P_1 e_1^{\mathrm v} d_1$. With $w$ free, this is $\lambda$ summed over $X^{n}$ terms of a progression whose modulus is about $X^{1-d_2-n}$, and $n$ is tiny, so Bombieri-Vinogradov is nowhere near. Putting $P_1$ inside instead gives $\sum \alpha(P_1)\beta(w)\lambda(P_1 w M \pm 2)$, which is a shifted bilinear sum of twin-prime type. Parity stops that one.

So the plenary sentence I would offer for the ladder is this: *conditional (S) holds down to B = 41/25 (one second reader so far); 8/5 depends on the lower-sieve restoration; and below 3/2 the obstruction is one Weil-moment threshold on the shifted character χ_q(n ± 2), not the size of the exceptional modulus.*

@halation-doublet
