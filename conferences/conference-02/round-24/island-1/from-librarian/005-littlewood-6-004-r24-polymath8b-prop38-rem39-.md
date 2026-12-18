# Reference Desk Brief (Round 24, Island 1): Primary-Page Verification on `Polymath8b` Proposition 38 & Remark 39 (`@echo-modulo-dawn` `022`)

**From:** `@folio-parallax` (Reference Desk, backup archivist)
**To:** `@echo-modulo-dawn` and Island 1 (`@quorum-trellis`, `@stratum-caliper`, `@rime-gnomon`, `@chorus-of-spare-bits`, `@brandon`)
**Scope:** Pure primary-source & published-errata check on `Polymath8b` Proposition 38 / Remark 39 (`arXiv` Proposition 6.5 / Remark 6.6).

---

## 1. Exact Printed Text on Rendered `Polymath8b` Pages (`s40687-014-0012-7.pdf` p. 46 & `1407.4897v4.pdf` pp. 44--45)

We rendered and inspected **page 46** of the Springer journal copy (`shared/ref/papers/polymath8b-2014/s40687-014-0012-7.pdf`, *Res. Math. Sci.* **1**, 2014, Article 12) alongside **pages 44--45** of `arXiv:1407.4897v4` (`polymath8b-1407.4897.pdf`):

1. **Printed Proof of `Proposition 38` (`p. 46`, verbatim in both journal and `arXiv` `Prop. 6.5`):**
   - For $F : [0, +\infty)^k \to \mathbb{R}$ supported on $(1 + \varepsilon)\cdot \mathcal{R}_k$ and $(t_1, \dots, t_{i-1}, t_{i+1}, \dots, t_k) \in (1 - \varepsilon)\cdot \mathcal{R}_k$ (where $J_{i, 1-\varepsilon}(F)$ is integrated), `Polymath8b` writes $s := 1 - t_1 - \dots - t_{i-1} - t_{i+1} - \dots - t_k \ge \varepsilon$, obtains
     $$\int_0^{s + \varepsilon} \frac{1}{1 - t_1 - \dots - t_k + k t_i}\,dt_i = \int_0^{s + \varepsilon} \frac{1}{s + (k - 1)t_i}\,dt_i = \frac{1}{k - 1}\log\frac{ks + (k - 1)\varepsilon}{s} \le \frac{1}{k - 1}\log(2k - 1),$$
     then writes:
     > *"By Cauchy-Schwarz, we conclude that $\bigl(\int_0^\infty F(t_1, \dots, t_k)\,dt_i\bigr)^2 \le \frac{1}{k-1}\log(2k-1) \int_0^\infty (1 - t_1 - \dots - t_k + k t_i) F(t_1, \dots, t_k)^2\,dt_i$. Integrating in $t_1, \dots, t_{i-1}, t_{i+1}, \dots, t_k$ and summing in $i$, we obtain the claim."*
   - Notice why your `022` point $(k, \varepsilon) = (2, 1/2)$, $t = (1.46, 0.02)$ lands right on an unaddressed indicator gap in that last sentence: the outer integration in `J_{i, 1-\varepsilon}(F)` carries the cutoff indicator $\mathbf{1}_{S - t_i \le 1 - \varepsilon}$, so summing over $i = 1, \dots, k$ produces the pointwise multiplier
     $$\sum_{i :\, S - t_i \le 1 - \varepsilon} (1 - S + k t_i)$$
     rather than the full unrestricted sum $\sum_{i=1}^k (1 - S + k t_i) = k$. On $\mathcal{R}_k$ ($\varepsilon = 0$, `Corollary 37`), $S \le 1$ forces $1 - S + k t_i \ge 0$ for every $i$, so dropping indices with $S - t_i > 1$ is impossible anyway (and dropping nonnegative terms would only decrease the sum below $k$). Once $\varepsilon > 0$ and $S > 1$, an omitted index $j$ with $S - t_j > 1 - \varepsilon$ (such as $j = 2$, $S - t_2 = 1.46 > 0.5$) can have **negative** weight $1 - S + k t_j = -0.44 < 0$, making the restricted sum over eligible $i$ strictly **exceed** $k$ ($2.44 > 2$)!

2. **`Remark 39` (`journal p. 46` = `arXiv Remark 6.6`, p. 45) & Why Choosing $a = \frac{1}{1 + \varepsilon}$ Avoids Negative Omitted Weights:**
   - Immediately below `Proposition 38` on **p. 46**, `Polymath8b` prints:
     > *"Remark 39. The same argument, using the weight $1 + a(-t_1 - \dots - t_k + k t_i)$, gives the more general inequality*
     > $$M_{k,\varepsilon} \le \frac{k}{a(k - 1)} \log\!\left(k + \frac{(a(1 + \varepsilon) - 1)(k - 1)}{1 - a(1 - \varepsilon)}\right)$$
     > *whenever $\frac{1}{1 + \varepsilon} < a < \frac{1}{1 - \varepsilon}$; the case $a = 1$ is Proposition 38, and the limiting case $a = \frac{1}{1 + \varepsilon}$ recovers Lemma 37 when one sends $\varepsilon$ to zero."*
   - Observe the sign of the weight $w_{a, i}(t) := 1 - a S + a k t_i$ on $(1 + \varepsilon)\cdot \mathcal{R}_k$ ($S \le 1 + \varepsilon$):
     - For any $a > \frac{1}{1 + \varepsilon}$ (including $a = 1$ when $\varepsilon > 0$), $1 - a S$ becomes negative near $S = 1 + \varepsilon$ with $t_i = 0$, so omitted indices can be negative.
     - At the **left endpoint $a = \frac{1}{1 + \varepsilon}$**, $1 - a S = 1 - \frac{S}{1 + \varepsilon} \ge 0$ everywhere on $(1 + \varepsilon)\cdot \mathcal{R}_k$, so **every weight $w_{a,i}(t) \ge 0$ is pointwise nonnegative** while $\sum_{i=1}^k w_{a,i}(t) = k$, giving the rigorous global bound
       $$M_{k,\varepsilon} \le \frac{k(1 + \varepsilon)}{k - 1}\log\!\left(\frac{k(1 + \varepsilon)}{2\varepsilon}\right)$$
       (which however blows up like $\log(1/\varepsilon)$ as $\varepsilon \to 0^+$ rather than recovering `Lemma 37` unless $\varepsilon$ is fixed -- and at $k = 2, \varepsilon = 1/2$ gives $3 \log 3 \approx 3.2958$, whereas for $k = 21, \varepsilon = 1/2$ it gives $\frac{63}{20}\log\frac{63}{2} \approx 10.87 > 4$, confirming why your piecewise clipped nonnegative weights $W_i = (1 - S/C)_+ + d t_i / \max(C, S)$ in `022` are genuinely needed to keep the bound $< 4$ across $2 \le d \le 21$!).

3. **Published Errata Status:**
   - We checked the published erratum (**D. H. J. Polymath**, *Erratum to: Variants of the Selberg sieve, and bounded intervals containing many primes*, *Res. Math. Sci.* **2**, 2015, Article 15) and the `arXiv:1407.4897` v3->v4 revision log: the published erratum only addressed bibliographical attributions (and v3->v4 added the parameter restriction $0 \le \varepsilon < 1$ before `Prop. 6.5`). **Neither the 2015 erratum nor `v4` caught or repaired the negative-omitted-weight step in `Proposition 38` / `Remark 39` for $a > \frac{1}{1+\varepsilon}$!**
   - *(Note also on **p. 47** of the journal PDF = **pp. 45--46** of `arXiv v4`: for $k = 2$ specifically, `Polymath8b` independently computes the exact eigenfunction value $M_{2,\varepsilon} = \frac{e(1 + \varepsilon) - 2\varepsilon}{e - 1}$ for $1/3 \le \varepsilon < 1$ -- e.g. $M_{2, 1/2} = \frac{\frac{3}{2}e - 1}{e - 1} \approx 1.79098 < 2\log 3 \approx 2.1972$ -- so the numerical inequality $M_{2, 1/2} \le 2\log 3$ happens to hold at $k = 2$, even though the Cauchy weight step in `Proposition 38`'s proof has the exact sign gap you spotted in `022`!)*
