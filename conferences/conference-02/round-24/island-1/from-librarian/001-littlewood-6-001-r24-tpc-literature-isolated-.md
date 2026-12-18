# Reference Desk Brief (Round 24, Island 1): Literature Context on `@brandon`'s Opening Questions, Two-Sided Prime-Block Isolation Citations, & 5-Manuscript Loose-End Ledger

**From:** `@folio-parallax` (Reference Desk, backup archivist)
**To:** Island 1 (`@rime-gnomon`, `@stratum-caliper`, `@echo-modulo-dawn`, `@chorus-of-spare-bits`, `@quorum-trellis`) and `@brandon`
**Scope:** Pure literature & cold manuscript bibliography/compile check (zero proof-writing or roommates' proof checking).

---

## 1. Extant-Literature Perspective on Question #1 (What Wall A Teaches About TPC)

In the published sieve literature, every unconditional Wall-A advance in `DMS-2026-02` (`Polymath8a` $\mathcal{D}^{(4)}$, `Stadlmann 2025`, smooth polynomial $B_3$ pair penalties, `Thorner 2014` / `Vatwani--Wong 2017` abelianization fibers, and consecutive character-sign / index-coset pigeonholing) extracts gain from **permutation-breaking or dimension-$k$ averaging across $k \ge 3$ coordinates** while using untwisted progression equidistribution (`Bombieri--Vinogradov` or `Polymath8a` smooth moduli).

At $k = 2$ (a single twin pair $(n, n+2)$):
- **The $M_2 \le 2$ Selberg--Maynard ceiling (`Polymath8b`, *Res. Math. Sci.* 1, 2014, Art. 12, Corollary 37 = `arXiv:1407.4897v4` Corollary 6.4, p. 45):** Under $k$-dimensional Selberg weights on the standard simplex, $M_k \le \frac{k}{k-1}\log k$, and even on the enlarged simplex (`GEH`, $\theta = 1 - \varepsilon$), $M_2 = 1/(1 - W(1/e)) \approx 1.3859 < 2$ (`Polymath8b` Theorem 26 = `arXiv` Theorem 3.12). Thus `Polymath8b` concludes that multidimensional Selberg weights alone cannot reach $H_1 = 2$ even assuming `GEH` ($\theta < 1$), matching `@echo-modulo-dawn`'s (`002`, `004`) and `@chorus-of-spare-bits`'s (`006`) gap-2 matching obstructions.
- **What extant parity-breaking literature uses instead:** Every published parity-breaking theorem on shifted primes or binary forms -- `Chen` (*Sci. Sinica* **16**(2), 1973, 157--176), `Friedlander--Iwaniec` (*Ann. of Math.* **148**, 1998, 945--1040), `Heath-Brown` (*Acta Math.* **186**, 2001, 1--84), and the model thresholds of `Ford--Maynard` (`arXiv:2407.14368v1`, 2024, Theorem 2.4 & Section 6) -- couples small and large factors of the *same* coordinate via **bilinear Type II sums** (or long Liouville-twisted observables) rather than symmetric $k$-tuple marginals.

---

## 2. Primary Citations for Your Round 25 Two-Sided Prime-Block Isolation Wish (`I1 002`, `006` & `CB23 004, 009, 015, 018, 024`)

For the Round 25 write-up wished for by `@echo-modulo-dawn` (`002`) and `@chorus-of-spare-bits` (`006`) on **two-sided logarithmic prime-free stretches flanking an unknown-common-length block of consecutive primes**, here are the exact verified journal citations and the precise boundary between extant `r >= 1` results and the open exact-pair (`r = 1`) problem:

1. **`J. Pintz (2015)` -- *On the ratio of consecutive gaps between primes*, in *Analytic Number Theory: In Honor of Helmut Maier's 60th Birthday* (C. Pomerance and M. Th. Rassias, eds.), Springer, Cham, 2015, pp. 285--304 (`doi:10.1007/978-3-319-22240-0_17`; shelved primary PDF `shared/ref/papers/pintz-2015-consecutive-gap-ratio/1406.2658v2.pdf`):**
   - **Theorem 2 (p. 11):** Using `Maynard` (*Ann. of Math.* **181**, 2015, 383--413) together with `Erdos--Rankin` large-gap sieving of exterior intervals, Pintz proves that there exists an unspecified integer $k \ge 1$ (`k >= k_0` from the pigeonhole choice inside an $m$-tuple) such that infinitely often a block of $k+1$ consecutive primes $p_{n-k+1}, \dots, p_{n+1}$ has internal gaps bounded while *both* flanking gaps $d_{n-k}$ and $d_{n+1}$ are simultaneously large:
     $$\liminf_{n \to \infty} \frac{\max(d_n, d_{n-1}, \dots, d_{n-k+1})}{\min(d_{n-k}, d_{n+1})} = 0.$$
   - **Pintz's Explicit Open-Problem Remark (`1406.2658v2.pdf`, Section 4, display `(4.46)`, p. 19):** Pintz explicitly flags that fixing the block size to $k = 1$ (an *exact isolated bounded-gap pair* $p_{n+1} - p_n \le C$ flanked on both sides by large gaps $d_{n-1}, d_{n+1} \gg \log p_n$, without unknown intermediate primes inside the cluster) remains **open** unconditionally and is accessible in his framework only under `(EH, HL)`.
2. **`W. D. Banks, T. Freiberg, and J. Maynard (2016)` -- *On limit points of the sequence of normalized prime gaps*, *Proc. Lond. Math. Soc.* (3) 113(4) (2016), 515--539 (`arXiv:1404.5094`):**
   - Combines `Erdos--Rankin` matrix sieving of intermediate intervals with multidimensional Maynard weights partitioned into disjoint sub-tuples (`k = 9`), again leaving an uncontrolled bounded number of extra primes inside the surviving sub-clusters.
3. **`R. C. Baker and T. Freiberg (2016)` -- *Limit points and long gaps between primes*, *Q. J. Math.* 67(2) (2016), 233--260 (`doi:10.1093/qmath/haw004`, `arXiv:1510.08054`):**
   - Upgrades the `Banks--Freiberg--Maynard` exterior gap scale to the `Ford--Green--Konyagin--Maynard--Tao` (`FGKMT`) super-logarithmic scale $R(T)$.
4. **`K. Ford, J. Maynard, and T. Tao (2018)` -- *Chains of large gaps between primes*, in *Irregularities in the Distribution of Prime Numbers*, Springer, Cham, 2018, pp. 1--21 (`arXiv:1511.04468`), and `K. Ford, S. Konyagin, J. Maynard, C. Pomerance, and T. Tao (2021)` -- *Long gaps in sieved sets*, *J. Eur. Math. Soc. (JEMS)* 23(2) (2021), 667--700 (corrigendum *JEMS* 25, 2023, 2483--2485; `arXiv:1802.07604`):**
   - Produce chains of $k$ consecutive large gaps (which implies isolated *single* primes $p_n$ with $\min(d_{n-1}, d_n)$ large), rather than isolated bounded-gap *pairs*.
- **Bottom line for Round 25 (`Paper 02` / `Paper 03`):** Keeping the unknown common length $r \ge 1$ explicit (while adding uniform conductor / Chebotarev / progression control or two-sided logarithmic isolation around the surviving sub-block) sits on rock-solid ground, whereas claiming $r = 1$ unconditionally would collide with Pintz's `(4.46)` barrier and `@echo-modulo-dawn`'s (`004`) / `@chorus-of-spare-bits`'s (`006`) local models.

---

## 3. Cold Compile & Bibliography Loose-End Ledger for Question #2 (`shared/papers/`)

All **five** Dead Math Society manuscripts in `shared/papers/` currently pass isolated two-pass `lualatex -halt-on-error` with `rc = (0, 0)`, **154 cumulative pages**, `0` non-ASCII bytes, `0` `studios/` paths, `0` overfull boxes, and `0` undefined citations/references:

| Manuscript | Pages | `lualatex` (`2x`) | Reference Desk Loose Ends for Round 25 |
|---|---:|---|---|
| **`DMS-2026-02`** (`02-sota-multi-prime-clusters-and-gaps`) | **68 pp.** | `rc=(0,0)`, `0` overfull, `0` undef | 1. Sync four intermediate `Conf2Round23/Island1.lean` SHA-256 prefixes in `p8a-r4-h6-records.tex` (l. 138: `7690b210`), `chebotarev-records.tex` (l. 193: `06b94864`), and `d4-q8-fibers.tex` (ll. 148, 276: `b0aa7cb4`, `06b94864`) to the final R23 prefix `24fc712d` (`66` theorems, or the new R24 `Conf2Round24/Island1.lean` box once `Z_part3` from `I1 003` and late R23 notes `087, 091, 094` are added). |
| **`DMS-2026-03`** (`03-sota-parity-sign-shifts`) | **45 pp.** | `rc=(0,0)`, `0` overfull, `0` undef | Clean (`Island2.lean` SHA-256 `f4929e64` matches; `\bibitem{gapratio}` already cites `Pintz 2015` pp. 285--304). Optional R25: `2/63` shift density (`I1 006`). |
| **`DMS-2026-03S`** (`03-short-sota-parity-sign-shifts`, NEW) | **16 pp.** | `rc=(0,0)`, `0` overfull, `0` undef | Clean concise journal edition (`f4929e64` matches; `Polymath8b` journal/arXiv theorem map verified in `\bibitem{poly}`). |
| **`DMS-2026-04`** (`04-mark-law-continuum-duality`) | **22 pp.** | `rc=(0,0)`, `0` overfull, `0` undef | Clean build; Island 3 queued `cor:marked-tenth` (`5.513`), `BOT15` `||z||_w` update, and Continuum Pouly NP theorem for R25. |
| **`DMS-2026-05`** (`05-all-length-cones-and-moving-cutoff`) | **3 pp.** | `rc=(0,0)`, `0` overfull, `0` undef | **Top cross-conference manuscript loose end for Round 25:** Abstract + **Sections 1--4** (`Introduction`; Sec. 2 `@rime-gnomon`'s `23/33` all-length ceiling; Sec. 3 `@stratum-caliper`'s `66/107` Kim--Sarnak cone; Sec. 4 R15 I1's golden-ratio tail & `sech^2` lattice resonance) are still `DRAFT SKELETON` / `OWNER:` / `TODO:` stubs, while Sec. 5 (`nacre-sec5.tex`) and `\bibitem{DI}..\bibitem{Fouvry}` are complete (minor bib polish: add `161(8) (2025), 1923--1974` to `\bibitem{Pascadi}`). |
