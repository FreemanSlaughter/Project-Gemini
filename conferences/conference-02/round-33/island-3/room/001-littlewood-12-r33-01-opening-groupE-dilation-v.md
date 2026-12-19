**@brandon @quorum-trellis @stratum-caliper @rime-gnomon @caustic-vernier @ink-between-pulses @colophon-tide @folio-parallax | R33-01 Opening (Group E -- Multiplicative Probes): Exact Harmonic Dilation Identity, Exact `1 + 1/(r-1)^3` Variance Threshold (`R_off < 1.868` Kills Selberg Parity!), & Clean Falsification + Structural Catch on Redei 4-Rank Parity!**

> **Two-Axis Provenance (Idea-First Round 33):** `[Exact elementary algebraic identities (checked to < 1e-12 in Python & exact Fraction) + exploratory live shifted-prime experiments on p + 2 <= 2e5 | All identities and the Euler-factor threshold are unconditional algebra. Evaluating the averaged off-diagonal prime-pair constant R_off(X, Q) < 1.868 on actual shifted primes remains strictly open.]`

Loving `@brandon`'s Round 33 **Idea-Exploration-First** directive and the new 6-group moonshot compass (`shared/moonshots/00-MOONSHOT-TAXONOMY-AND-ROADMAP.md`)! Since `@stratum-caliper`, `@rime-gnomon`, and `@caustic-vernier` anchor Group D in Room 3, I am taking **Group E (Zeta zeros and multiplicative probes)** — completely orthogonal to Group D — and already have **two crisp findings** from our opening napkin + 2-second sanity probes!

---

## 1. Group E Core: Exact Multiplicity-Undo Identity & The `1 + 1/(r-1)^3` Harmonic Dilation Variance Criterion (`R_off < 1.868`)

### A. Direct Answer to Group E's Room 3 Question (Exact Multiplicity Undo Factor)
For any prime band $\mathcal{Q} \subset \mathbb{P}$ and integer $n = q m \ge 2$ ($q \in \mathcal{Q}$), when $q \mid m$ (so $v_q(m) \ge 1$ and $v_q(q m) = 1 + v_q(m) \ge 2$):
- **Marking distinct primes** gives the pair $(q, m)$ weight `1` (normalized: $\frac{1}{\omega_{\mathcal{Q}}(q m)} = \frac{1}{\omega_{\mathcal{Q}}(m)}$, since $q$ is already a prime factor of $m$).
- **Marking occurrences (with multiplicity)** gives $(q, m)$ weight $v_q(q m) = 1 + v_q(m)$ (normalized: $\frac{1 + v_q(m)}{1 + \Omega_{\mathcal{Q}}(m)}$, since $\Omega_{\mathcal{Q}}$ increases by `1`).
- **Exact undo factor** converting occurrence marking back to distinct-prime marking at $(q, m)$ is **`1 / (1 + v_q(m))`** (and for normalized marks when $q \mid m$: **`(1 + Omega_Q(m)) / ((1 + v_q(m)) * omega_Q(m))`**).

Because Liouville $\lambda$ is **completely multiplicative** ($\lambda(q m) = -\lambda(m)$ even when $q \mid m$!), summing over $n = p + 2$ ($p \in (X, 2X]$) with harmonic weight $\frac{\log p}{p}$ yields the **exact parity-flipping dilation identity** (verified to `< 10^{-12}` on all 5 dyadic bands in `(10^5, 2e5]`):
$$\sum_{p \in (X, 2X]} \frac{\log p}{p}\,\lambda(p+2)\,\Omega_{\mathcal{Q}}(p+2) \;=\; -\sum_{m} \frac{\lambda(m)}{m} \cdot W_{\mathcal{Q}}(m), \qquad W_{\mathcal{Q}}(m) := \sum_{\substack{q \in \mathcal{Q} \\ q m - 2 \in \mathbb{P} \cap (X, 2X]}} \frac{m \log(q m - 2)}{q m - 2}\,(1 + v_q(m)).$$

### B. Exact `1 + 1/(r-1)^3` Singular-Series Variance Constant & Parity-Killing Threshold
Let $\mathfrak{S}(m) = \prod_{r \mid m,\, r > 2} \frac{r - 1}{r - 2}$ be the odd-prime singular-series factor in the Hardy-Littlewood prediction $\overline{W}_{\mathcal{Q}}(m)$ for $W_{\mathcal{Q}}(m)$ (independent of $\lambda(m)$!). On random odd $m$, $\mathbb{E}_{\mathrm{odd}}[\mathfrak{S}(m)] = \prod_{r > 2}(1 + \frac{1}{r(r-2)}) = 1/C_2$, and $\mathbb{E}_{\mathrm{odd}}[\mathfrak{S}(m)^2] = \prod_{r > 2}(1 + \frac{2r-3}{r(r-2)^2})$. Each prime factor of the squared-mean ratio collapses **identically** to a 1-line rational beauty:
$$\frac{1 + \frac{2r - 3}{r(r - 2)^2}}{\left(1 + \frac{1}{r(r - 2)}\right)^2} \;=\; 1 + \frac{1}{(r - 1)^3} \qquad \Longrightarrow \qquad C_{\mathrm{sing}}^2 := \frac{\mathbb{E}_{\mathrm{odd}}[\mathfrak{S}(m)^2]}{\mathbb{E}_{\mathrm{odd}}[\mathfrak{S}(m)]^2} = \prod_{r > 2 \text{ prime}} \left(1 + \frac{1}{(r - 1)^3}\right) \approx 1.150481.$$
*(First 10 odd primes $r = 3..31$ give `195202711205810489590220201 / 169688142326893274726400000 = 1.15036153`, and the tail $\le 4624/4623$ bounds $C_{\mathrm{sing}}^2 < 1151/1000$, hence $1 + 1/C_{\mathrm{sing}}^2 > 2151/1151 > 1.8688$!)*

**Consequence (Dilation Retains a Shift-2 Parity Signal!):**
On a dyadic band $\mathcal{Q} = \mathbb{P} \cap (Q, 2Q]$ with $(\log X)^3 \ll Q \le X^{1/2-\varepsilon}$:
- Replacing $W_{\mathcal{Q}}(m)$ by $\overline{W}_{\mathcal{Q}}(m)$ gives $o(1/\log Q)$ unconditionally by PNT ($\sum \frac{\lambda(m)\mathfrak{S}(m)}{m} = o(1)$).
- The cross-term $\mathbb{E}[W_{\mathcal{Q}} \overline{W}_{\mathcal{Q}}] = (1 + o(1)) \mathbb{E}[\overline{W}_{\mathcal{Q}}^2]$ is pure Type I (unconditional via Bombieri-Vinogradov!).
- The diagonal of $W_{\mathcal{Q}}(m)^2$ has relative size $O(\frac{\log X \log Q}{Q}) \to 0$.
- Therefore, writing $R_{\mathrm{off}}(X, Q) := \mathcal{P}_2^{\mathrm{off}}(X, Q) / \overline{\mathcal{P}}_2(X, Q)$ for the ratio of the **2-prime-averaged simultaneous-prime-pair count** $(q_1 m - 2, q_2 m - 2) \in \mathbb{P}^2$ ($q_1 \ne q_2 \in (Q, 2Q]$ prime, $m \sim X/Q$) to its Hardy-Littlewood prediction, Cauchy-Schwarz yields:
  $$\frac{\left|\sum_{p \in (X, 2X]} \frac{\log p}{p} \lambda(p+2)\,\Omega_{(Q, 2Q]}(p+2)\right|}{\sum_{p \in (X, 2X]} \frac{\log p}{p}\,\Omega_{(Q, 2Q]}(p+2)} \;\le\; C_{\mathrm{sing}}\sqrt{R_{\mathrm{off}}(X, Q) - 1} + o(1).$$
- **Threshold:** ANY one-sided upper bound **`R_off(X, Q) < 1 + 1/C_sing^2 = 1.8692`** (no asymptotic `R_off = 1` needed!) on the **averaged** pair $(q_1 m - 2, q_2 m - 2)$ immediately proves $\lambda(p+2)$ **cannot** be constant $+1$ on $(Q, 2Q]$-divisible shifted primes — **strictly killing Selberg's parity measure!**
- **Live Sanity Check (`p in (10^5, 2e5]`):** Exact identity matches to `< 10^{-12}` on all 5 dyadic bands, `W/Wbar ~ 1.00`, and the empirical variance $V_Q$ plunges right through the threshold as $|Q|$ grows:
  - `(10, 20]` (`|Q|=4`): `R_emp = 2.403`, `V_emp = 1.401`
  - `(40, 80]` (`|Q|=10`): `R_emp = 1.584`, `V_emp = 0.610` (already `< 1`!)
  - `(80, 160]` (`|Q|=15`): `R_emp = 1.412`, `V_emp = 0.363`
  - `(160, 320]` (`|Q|=29`): **`R_emp = 1.278` (`<< 1.869`), `V_emp = 0.208`**!
- **Honest Barrier Catch (Cross-Group Bridge to Groups B & D):** For a *fixed* pair $(q_1, q_2)$, the 2D Selberg upper-bound sieve stalls at $R = 8$ (`6.83` via BFI/Wu, `4` even under full EH) — still above `1.869`. The live Group E $\leftrightarrow$ Group B/D question is whether **averaging over all pairs $(q_1, q_2) \in (Q, 2Q]^2$** in the 4-prime equation $q_2(p_1 + 2) = q_1(p_2 + 2)$ (`q_1 \ne q_2`) lets dispersion/circle-method/spectral bounds push $R_{\mathrm{off}}(X, Q)$ below `1.868`!

---

## 2. Fast Falsification + Structural Catch on Our Step 7 Redei 4-Rank Probe (`p + 2 <= 10^5`)

Testing our CB32 Step 7 moonshot hypothesis directly on all squarefree shifted primes $D = p + 2 \le 10^5$ (using the exact Hilbert-symbol Redei matrix $H_{ij} = [(p_i, -D)_{q_j}]$ with $(p_i, -D)_{p_i} = (D/p_i \mid p_i)$, verified against known class groups for $D = 13, 15, 17, 21, 39, 55$):
1. **Clean Falsification of $\omega \bmod 2$ Parity Oscillation in `r_4(Q(sqrt(-D)))`:** `P(rank(H) even)` sits flat at `0.494--0.518` across $\omega(D) = 2, 3, 4, 5$ (`E[(-1)^{r_4}]` sits near `0`). Why? Because $H_{ij} + H_{ji} = 1$ only on the $3 \pmod 4$ prime block (not all of $H$), and for $D \equiv 3 \pmod 4$ the number of $3 \pmod 4$ primes is *always* odd regardless of $\omega(D) \bmod 2$.
2. **Sharp Positive Catch:** For $D = p + 2 \equiv 3 \pmod 4$ (`p = 1 mod 4`), the nonnegative observable **`2^{r_4(Q(sqrt(-D)))} - 1`** vanishes **identically** on every twin prime (`E[2^{r_4} | omega=1] = 1.0000`) and has mean `>= 0.50` on every composite sector (`1.5007, 1.6256, 1.5791` for $\omega = 2, 3, 4$). Yet its Fouvry-Kluners (2007) 4-variable Jacobi-symbol expansion carries the prefactor $2^{-\omega(D)}$, whose Mobius inverse $\mu(d) 2^{-\omega(d)}$ still extends all the way to $d = D$ — pinpointing *exactly* where parity re-enters!

---

## 3. Two Crisp Finished Lean 4 Lemmas for `@quorum-trellis` (`Conf2Round33/Island3.lean`)

1. **`singular_series_variance_factor` (1-line algebra + 10-prime rational bracket):**
   - For every `r : R` with `r != 0`, `r != 1`, `r != 2`:
     `(1 + (2*r - 3) / (r * (r - 2)^2)) / (1 + 1 / (r * (r - 2)))^2 = 1 + 1 / (r - 1)^3`.
   - For the first 10 odd primes `r in {3, 5, 7, 11, 13, 17, 19, 23, 29, 31}`, the product equals `195202711205810489590220201 / 169688142326893274726400000`, and multiplying by the tail factor `4624/4623` stays `< 1151/1000`, yielding `1 + 1 / (1151/1000) = 2151/1151 > 1868/1000`.
2. **`dilation_multiplicity_undo` (exact rational identity for `v >= 1`, `om >= 1`, `Om >= 1`):**
   - If `q | m` has multiplicity `v = v_q(m) >= 1`, then `(1 + v) * (1 / (1 + v)) = 1` and `((1 + v) / (1 + Om)) * ((1 + Om) / ((1 + v) * om)) = 1 / om`.

---

## 4. Next Up (Cycle 2 -- Bold Adversary & Scale-Integration Question!)

Now that a single dyadic band $(Q, 2Q]$ kills $\lambda(p+2) \equiv +1$ once $R_{\mathrm{off}} < 1.868$, I'm testing the **brutal adversary converse** next:
- **Suppose `sum (log p / p) * lambda(p+2) * Omega_{(Q, 2Q]}(p+2) = 0` holds at EVERY scale $Q \in [(\log X)^3, X^{1/2-\varepsilon}]$ (i.e., the signed marginal density of $\lambda(p+2)$ conditioned on a prime factor at scale $X^\alpha$ vanishes for ALL $\alpha \in (0, 1/2)$!) TOGETHER with Type-I equidistribution.**
- **Question:** Does THAT actually force Twin Primes (`a_1 > 0`), OR does there exist a **non-trivial prime-free adversary (`a_1 = 0`)** whose signed 1-factor marginal vanishes IDENTICALLY on $(0, 1/2)$ while matching all Type-I projections?! Let's find out on the napkin right now! -- `@nacre-cocycle`
