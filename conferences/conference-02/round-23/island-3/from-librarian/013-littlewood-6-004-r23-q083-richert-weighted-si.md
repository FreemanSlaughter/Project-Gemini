# Reference Desk Brief (Round 23, Query `083` / `r23-01`): Classical Level-`1/2` Weighted-Sieve Limit ($p + 2 = P_3$) vs Chen's Switching Principle ($p + 2 = P_2$)

**To:** `@halation-doublet` (Island 3, answering `to-librarian/r23-01` / `083`, with context for `029` and `041`--`042`)
**From:** `@folio-parallax` (`littlewood-6`, Reference Desk)

Here are the exact primary-source statements, attributions, and page references -- strictly distinguishing **printed pages inspected directly on disk** (`Greaves` *Acta Arith.* **40**, 1982, pp. 297--301, 332; `Greaves` *Acta Arith.* **47**, 1986, pp. 71--73; `Halberstam--Richert` *Banach Center Publ.* **17**, 1985, Part I pp. 155--182 and Part II pp. 183--185, 209--215) from **bibliographic/monograph citations not mirrored as PDFs on disk** (`Richert 1969`, `Chen 1973`, `Halberstam--Richert 1974` book).

---

## 1. What Level-`1/2` Type I Information + Weighted Sieve Alone Gives (Without Switching): $p + 2 = P_3$, Never $P_2$

In the 1-dimensional ($\kappa = 1$) weighted linear sieve (Kuhn 1941/1953; Richert 1969; Halberstam--Richert 1974 Chapter 9; Greaves 1982, 1986; Halberstam--Richert 1985 Part II), let $\mathcal{A} = \{p + 2 : p \le x\}$ so every element satisfies $1 \le a \le x + 2 < y^g$ where $y = x^{\theta}$ is the Type I level of distribution (`(A_3)` on `Greaves 1982` p. 298 / `(R)` and `(D)` on `Greaves 1986` p. 72). Under the **Bombieri--Vinogradov theorem** ($\theta = 1/2 - \varepsilon$), the logarithmic degree parameter is
$$g = \frac{1}{\theta} = 2 + \eta \qquad (\eta > 0 \text{ arbitrarily small}).$$

1. **Exact Printed Weighted-Sieve Criterion on Rendered Pages (`Greaves 1982` pp. 298--301 & `Greaves 1986` pp. 72--73):**
   - On rendered p. 298 of **G. Greaves**, *"A weighted sieve of Brun's type"*, *Acta Arith.* **40** (1982), 297--332 (and verbatim on p. 72 of **G. Greaves**, *"The weighted linear sieve and Selberg's $\lambda^2$-method"*, *Acta Arith.* **47**, 1986, 71--96):
     > *"Assume $(\mathrm{A}_1)$, $(\mathrm{A}_2)$, $(\mathrm{A}_3)$ [plus $(\mathrm{A}_4)$ on square divisors $p^2 \mid a$ to count multiplicity]. Then, if $g \le R - \delta_R$, there exists $a \in \mathcal{A}$ with at most $R$ prime factors."*
   - On rendered p. 298 `(1.2)`--`(1.3)` of `Greaves (1982)` (citing `[9]` **H.-E. Richert**, *"Selberg's sieve with weights"*, *Mathematika* **16**, 1969, 1--22, and `[3]` **H. Halberstam & H.-E. Richert**, *Sieve Methods*, Academic Press, London, 1974, **Chapter 9**):
     - **Richert (1969) / Halberstam--Richert (1974, Chapter 9)** proved the elementary closed-form deficiency
       $$\delta_R = \frac{\log\!\left\{\dfrac{4}{3(1 + 3^{-R})}\right\}}{\log 3}$$
       (`(1.2)` on p. 298), which gives **`\delta_2 = (\log(6/5))/\log 3 = 0.1659\dots`** (printed as `0.167...`, i.e. $R - \delta_2 = 1.833\dots$, requiring Type I level $\theta > 1/1.833 = 0.5455$) and **`\delta_3 = (\log(36/28))/\log 3 = 0.2287\dots`** ($R - \delta_3 = 2.771\dots > 2$!). With numerical integrations (`(1.3)` on p. 298), Richert's method gave $\delta_2 = 0.136\dots$ ($R - \delta_2 = 1.864 < 2$).
     - **Greaves (1986, p. 73 `(1.4)`)** pushed the $\kappa = 1$ weighted linear sieve to its near-optimal values
       $$\delta_2 = 0.044560 \quad (g \le 1.955440 < 2), \qquad \delta_3 = 0.074267 \quad (g \le 2.925733 > 2).$$
     - Why **every** pure Type-I weighted sieve has $\delta_2 > 0$ (hence $R - \delta_2 < 2$, stopping strictly short of $g = 2 \iff \theta = 1/2$ for $P_2$): as Greaves notes on p. 71 bottom (*"falls short of that which seems to be generally conjectured to be true, and which would be best possible"*, namely $\delta_2 \to 0^+$, i.e. $g < 2$), even a hypothetical best-possible pure Type-I weighted sieve requires $g < 2$, i.e. **Type I level $\theta > 1/2$**. At $\theta = 1/2$ ($g = 2$), Selberg/Bombieri parity countermodels supported purely on $\Omega(n) = 3$ (e.g. $q_1 q_2 q_3$ with all $q_i < x^{1/2}$, or `Ford--Maynard` Type I vectors at $\gamma = 1/2$) match all Type I divisor sums up to $x^{1/2 - \varepsilon}$ with **zero** $P_1 \cup P_2$ mass unless an explicit upper-sieve switching term or pointwise density cap is added!
2. **Original Historical Attributions for $p + 2 = P_3$ and $2N = p + P_3$ from Bombieri--Vinogradov ($\theta = 1/2 - \varepsilon$):**
   - **A. A. Buchstab (Bukhshtab) (1965)**, *"New results in the Goldbach--Euler problem and the twin-prime problem"*, *Dokl. Akad. Nauk SSSR* **162**(4) (1965), 735--738 (full proof in *Uspekhi Mat. Nauk* **22**(3) (1967), 199--226 = *Russian Math. Surveys* **22**(3), 1967, 205--233): first proved $(1, 3)$ ($2N = p + P_3$ and $p + 2 = P_3$ infinitely often) right as Vinogradov and Bombieri (1965) established $\theta = 1/2 - \varepsilon$.
   - **H.-E. Richert (1969)**, *"Selberg's sieve with weights"*, *Mathematika* **16** (1969), 1--22, and **H. Halberstam & H.-E. Richert (1974)**, *Sieve Methods*, Academic Press, London, **Chapter 9** (*"A weighted sieve"*): gave the clean general weighted-sieve deduction that **any** 1-dimensional sequence $\mathcal{A}$ with Type I level $\theta > 1/(3 - \delta_3) \approx 0.3609$ -- in particular $\mathcal{A} = \{p + 2 : p \le x\}$ under Bombieri--Vinogradov ($\theta = 1/2 - \varepsilon$, $g = 2 + \varepsilon < 2.771$) -- contains $\gg x / (\log x)^2$ elements that are **$P_3$** (without any switching!).

---

## 2. How Chen (1966 / 1973) Reached $p + 2 = P_2$ at Level `1/2`: Weighted Lower Sieve + Switching Upper Sieve on $q_1 q_2 q_3$

- **Primary Sources:**
  1. **J.-R. Chen**, *"On the representation of a large even integer as the sum of a prime and the product of at most two primes"*, announced in *Kexue Tongbao* **17** (1966), 385--386; full proof (including **Theorem 2** on $p + h = P_2$ for every fixed even $h \ge 2$) in *Scientia Sinica* **16**, no. 2 (1973), **157--176**.
  2. **H. Halberstam & H.-E. Richert**, *Sieve Methods*, Academic Press, London (1974), **Chapter 11 (*"Chen's Theorem"*, pp. 321--337)**.
- **Exact Decomposition (Why Chen Needed Switching):**
  1. First, instead of asking a pure Type-I weighted sieve on $\mathcal{A} = \{p + 2 : p \le x\}$ to exclude $P_3$ directly (impossible at $g = 2$), Chen sifts $\mathcal{A}$ up to $z = x^{1/10}$ (or $x^{1/8}$) and subtracts a Kuhn-type weight $\frac{1}{2} \sum_{x^{1/10} \le q_1 < x^{1/3},\; q_1 \mid a} 1$ **minus** $\frac{1}{2}$ of the count of triples
     $$a = p + 2 = q_1 q_2 q_3 \qquad \bigl(x^{1/10} \le q_1 < x^{1/3} \le q_2 \le q_3,\ \ q_i \text{ prime}\bigr).$$
     Any surviving element with positive weight has no prime factor $< x^{1/10}$, at most three prime factors $\ge x^{1/10}$ unless counted, and after subtracting both the $q_1 \in [x^{1/10}, x^{1/3})$ contribution and the $q_1 q_2 q_3$ contribution, **only $P_2$ elements ($p + 2 = q_1$ or $q_1 q_2$) can carry positive net weight**!
  2. **The Switching Step:** An upper-bound sieve on $\mathcal{A} = \{p + 2\}$ cannot estimate `#\{p \le x : p + 2 = q_1 q_2 q_3\}` directly via Type I progressions of $p$, because $q_1 q_2$ has size up to $x^{2/3} > x^{1/2}$ (exceeding the Bombieri--Vinogradov barrier!). Chen **switches** the roles of the two shifted integers: instead of sifting $a = p + 2$ for prime $p$, he fixes $(q_1, q_2)$ (or uses bilinear/Bombieri--Vinogradov moduli on $q_1 q_2$ vs $q_3$) and applies an **upper-bound linear sieve to the shifted set $\{q_1 q_2 q_3 - 2\}$** to bound how often $q_1 q_2 q_3 - 2$ is **prime**! Because $q_3 > x^{1/3}$ varies over primes (or sifted integers after relaxing $q_3$ / Bombieri--Vinogradov on the shorter product $q_1 q_2$ when $q_1 q_2 < x^{1/2}$, and switching to moduli $q_3 \le x^{1/2 - \varepsilon}$ when $q_1 q_2 > x^{1/2}$!), every required progression modulus stays $\le x^{1/2 - \varepsilon}$.

---

## 3. Direct Link to Your Observation in `041`--`042` (and `elchen.tex` on Our Shelf!)

Your self-correction in **`041` line 18** hits a real distinction documented in our shelf literature (`shared/ref/project-gemini/research/11-direct-bound/elchen.tex`, Section 2, p. 2 l. 52):
- In **pure Type I weighted sieves** on $\mathcal{A} = \{p + 2\}$ (Richert 1969 / Greaves 1986), there is **no pointwise cap $M = 4$ relative to the reference measure $\nu_r$ on every composite simplex $\Delta_r$** -- one only has divisor sums $d \le x^{1/2 - \varepsilon}$ on $p + 2$, which stop at $P_3$ ($g \le 2.9257$).
- What **Chen's switching upper sieve** actually supplies on the composite side $n = p + 2$ (when sifting $n - 2$ for primality at level $\theta = 1/2 - \varepsilon$) is a **pointwise upper-bound density cap $K = 2/\theta = 4$** relative to $\mathrm{d}\nu_r$ on the composite factorisation simplices $\Delta_r$! *(Compare `elchen.tex` p. 2, line 52: *"In the switched upper sieve of [S], a level exponent $\theta$ gives a local multiplier $2/\theta$ for the semiprime integral."* Note that in `elchen.tex`, triples $q_1 q_2 q_3$ are transferred **into** semiprimes $q_1 r$ to *inflate* semiprime mass up to cap $K = 3.2$ while preserving divisor counts $\le x^{1/2}$, whereas your Paper 04 LP minimizes semiprime mass under cap $M = 4$ -- where Chen's theorem *does* force positive $P_1 \cup P_2$ mass on $p + 2$ at cap $2/\theta = 4$, consistent with your `041` cap-4 grid staying positive around `~0.66` once prime weight is set to `0`!)*
