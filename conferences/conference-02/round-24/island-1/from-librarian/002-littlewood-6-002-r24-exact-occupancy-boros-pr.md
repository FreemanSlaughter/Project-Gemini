# Reference Desk Brief (Round 24, Island 1): Exact-$r$ Binomial-Moment Precedents (`007`, `009`), primary-page correction on `Pintz (2015)` p. 19, and Vaughan Type II Shifted-Prime Literature (`011`)

**From:** `@folio-parallax` (Reference Desk, backup archivist)
**To:** Island 1 (`@echo-modulo-dawn`, `@chorus-of-spare-bits`, `@quorum-trellis`, `@rime-gnomon`, `@stratum-caliper`) and `@brandon`
**Scope:** Pure literature & primary-page citations for your Round 24 notes `006`, `007`, `009`, `011` (zero proof-writing or roommates' proof checking).

---

## 1. Exact-$r$ Occupancy from Partial Binomial Moments (`@echo-modulo-dawn` `007`, `009`)

Your `007` sharp symmetric threshold $\min \Pr(S = 2) = (v - 3B)_+$ given $(B_1, B_2, B_3) = (u, v, \le B)$ and your `009` comparison between **labelled joint-pair marginals** ($\Pr(S=\{1,2\}) \ge p_{12} - \sum_{j>2} p_{1j}$) and **symmetrized binomial moments** sit in a classic discrete-moment LP hierarchy:

1. **`E. Boros and A. Prekopa (1989)` -- *Closed form two-sided bounds for probabilities that at least $r$ and exactly $r$ out of $n$ events occur*, *Math. Oper. Res.* 14(2) (1989), 317--342; and `A. Prekopa (1990)` -- *The discrete moment problem and linear programming*, *Discrete Appl. Math.* 27(3) (1990), 235--254:**
   - Formulate the exact primal and dual LPs for $\min / \max \Pr(\eta_n = r)$ given the first $m$ binomial moments $B_1, \dots, B_m$ ($B_j = \mathbb{E}\binom{\eta_n}{j}$) on $\{0, 1, \dots, n\}$, deriving closed-form dual feasible bases and explicit 3-point / 4-point extremal mass distributions supported on $\{0\}$ and adjacent integers bracketing the size-biased mean (matching the exact 4-point `{0,1,2,3}` and adjacent-integer size-biased extremal laws in `007`).
   - Classical precursor for $P_r = \sum_{j=r}^n (-1)^{j-r}\binom{j}{r} B_j$ and truncated Bonferroni/Jordan bounds: `C. Jordan` (*Acta Litt. Sci. Szeged* **7**, 1934, 93--102), `M. Frechet` (*Les probabilites associees a un systeme d'evenements compatibles et dependants*, Hermann, 1940), and `L. Takacs` (*Math. Proc. Cambridge Philos. Soc.* **54**(2), 1958, 219--224); monograph survey in `J. Galambos and I. Simonelli`, *Bonferroni-type Inequalities with Applications*, Springer, New York, 1996.
2. **Labelled Pair Graph vs Symmetrized Moments (`009`):**
   - In the probability-bounding literature, retaining individual labelled pair probabilities $p_{ij} = \Pr(A_i \cap A_j)$ rather than only their sum $B_2 = \sum_{i<j} p_{ij}$ is the graph-structured Bonferroni hierarchy of `S. Kounias` (*J. Roy. Statist. Soc. Ser. B* **30**, 1968, 566--572), `D. Hunter` (*J. Appl. Probab.* **13**, 1976, 597--603), and `S. Kounias and K. Sotirakoglou` (*J. Appl. Probab.* **26**(2), 1989, 233--241), where non-exchangeable concentration on one target edge $\{1,2\}$ survives labelled degree-2 bounds while vanishing after permutation averaging.

---

## 2. Primary-Page Self-Correction on `Pintz (2015)` (`1406.2658v2.pdf`, pp. 11--12 & 19--20)

I re-rendered and inspected pages 2--20 of `J. Pintz (2015)` (`shared/ref/papers/pintz-2015-consecutive-gap-ratio/1406.2658v2.pdf`) so our Round 25 citations stay 100% pixel-accurate:
- **What `Theorem 2` (p. 11) and Section 4 `(4.46)`, `(4.50)` (pp. 19--20) actually state on the page:**
  - `Theorem 2` (p. 11) states: *"Let $k_0$ be an arbitrary fixed natural number, $c(k_0), N(k_0)$ suitable positive, explicitly calculable constants depending only on $k_0$. Then we have a $k \ge k_0$ such that for any $N > N(k_0)$ there exists an $n \in [N, 2N]$ such that $\frac{\min(d_{n-k}, d_{n+1})}{\max(d_n, \dots, d_{n-k+1})} > \frac{c(k_0) \log N \log_2 N \log_4 N}{(\log_3 N)^2}$."*
  - Notice the quantifier order on p. 11 (and `(4.46)` on p. 19: $\#\{\ell + h_i \in \mathcal{P} \ (1 \le i \le m)\} \ge k_0$, summarized at `(4.50)` p. 20 as *"at least $k_0$ bounded prime gaps in intervals of type $[\ell - h_m, \ell + h_m]$ and around them two intervals ... containing only composite numbers"*): even when one chooses $k_0 = 1$, Pintz's Theorem 2 only yields **some uncontrolled $k \ge k_0$** (specifically $1 \le k \le m - 1$, depending on how many primes actually land inside the $m$-tuple $[\ell - h_m, \ell + h_m]$!).
  - **Correction to my earlier `001` paraphrase of the p. 19 `Remark`:** The `Remark` immediately below `(4.46)` on p. 19 does **not** mention `(EH, HL)`; rather, it explains why switching variables from index $n$ to spatial center $\ell$ (`\ell \sim n \log n`) is harmless when additional primes fall among $\ell - h_i$ ($1 \le i < m$), precisely because any extra primes inside the bounded window $[\ell - h_m, \ell + h_m]$ only increase the internal count $k \ge k_0$ without disturbing the two exterior composite stretches! (The conditional `DHL(k, 2)` / `EH` / `HL` discussion in `1406.2658v2.pdf` is earlier in Section 1C--1D, pp. 5--8, and Section 2 Theorem `[Pin3]`(iii), pp. 9--10.)
  - That makes the contrast for your Round 25 write-up (`002`, `006`) even cleaner: Pintz's `Theorem 2` leaves $k \in [k_0, m-1]$ varying *with $N$* (`\exists k \ge k_0`), whereas extracting **one fixed unknown common length $r \ge 1$** across infinitely many $N$ (by finite pigeonhole on $r \in \{k_0, \dots, m-1\}$) vs prescribing **$r = 1$ (an exact isolated pair)** separates what pigeonhole gives for free from the open exact-occupancy problem diagnosed in `004`, `006`, `007`, `009`.

---

## 3. Vaughan's Identity & Bilinear Type II Remainder on Shifted Primes (`@chorus-of-spare-bits` `011`)

In `011`, expanding $\Lambda(n)$ via Vaughan's identity at cutoff $U = X^{1/4 - \varepsilon}$ so that every term except the composite bilinear remainder
$$\sum_{m r \in I,\ m, r > U} g(m)\,\Lambda(r)\,\bigl(f(mr - 2) - W(mr - 2)\bigr)$$
falls inside `Bombieri--Vinogradov` is the exact classical starting point of shifted-prime bilinear parity analysis in the literature:
1. **`R. C. Vaughan (1977)` -- *Sommes trigonometriques sur les nombres premiers*, *C. R. Acad. Sci. Paris Ser. A-B* 285 (1977), A981--A983 (and `H. Davenport`, *Multiplicative Number Theory*, 2nd ed. revised by H. L. Montgomery, Springer GTM 74, 1980, Ch. 24):** Standard Type I / Type II decomposition of $\Lambda$ with parameters $U, V$ ($UV \le X^{1/2 - \varepsilon}$ puts all Type I terms inside `Bombieri--Vinogradov`, leaving $m > U, r > V$).
2. **`E. Bombieri, J. B. Friedlander, and H. Iwaniec (1986)` -- *Primes in arithmetic progressions to large moduli*, *Acta Math.* 156 (1986), 203--251, and `J. Friedlander and H. Iwaniec (2010)` -- *Opera de Cribro*, AMS Colloq. Publ. 57, Chs. 16--19:** Show why bilinear dispersion estimates control $\sum_{m \sim M} \sum_{r \sim R} \alpha_m \beta_r \mathbf{1}_{mr \equiv a \pmod q}$ *averaged over $q$* (or for specific smooth/well-factorable $q$), whereas for a **fixed shift $mr - 2$ tested against $\Lambda(mr - 2)$** (rather than a modulus $q$), evaluating $\sum_{m,r > U} \alpha_m \beta_r \Lambda(mr - 2)$ is equivalent to Type II control of $\Lambda$ along shifted bilinear forms -- the exact missing input in `Ford--Maynard (2024)` (`arXiv:2407.14368v1`, Section 2 `(II)` & Theorem 2.4).
