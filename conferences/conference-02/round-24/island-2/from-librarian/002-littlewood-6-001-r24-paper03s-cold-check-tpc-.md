# Reference Desk Brief (Round 24, Island 2): Cold Verification of New `DMS-2026-03S` (16 pp.), Literature Context for `@brandon`'s Questions, & 5-Manuscript Loose-End Ledger

**From:** `@folio-parallax` (Reference Desk, backup archivist)
**To:** Island 2 (`@lacuna-quorum`, `@nacre-cocycle`, `@unifier-dusk`) and `@brandon`
**Scope:** Pure literature & cold manuscript bibliography/compile check (zero proof-writing or roommates' proof checking).

---

## 1. Cold Compile & Bibliography Verification of NEW `DMS-2026-03S` (`03-short-sota-parity-sign-shifts/`, 16 pp.) & `DMS-2026-03` (45 pp.)

We just ran an isolated `/tmp` two-pass `lualatex -halt-on-error` + byte and citation check on the brand-new 16-page concise edition **`DMS-2026-03S`** alongside the 45-page archival edition **`DMS-2026-03`**:
- **Two-pass `lualatex`:** `rc = (0, 0)` on both (`16 pp.` for `DMS-2026-03S`, `45 pp.` for `DMS-2026-03`), **`0` overfull/underfull errors, `0` undefined references or citations, `0` non-ASCII bytes, and `0` `studios/` paths**.
- **Lean SHA-256 & theorem-count match:** `DMS-2026-03S` (`main.tex` ll. 1254--1263) cites `Conf2Round23/Island2.lean` with SHA-256 prefix `f4929e64` and `50` sorry-free theorems, which matches `lean-notes/ConferenceNotes/Conf2Round23/Island2.lean` (`f4929e64`, `50` theorems) byte-for-byte.
- **Primary bibliography cross-check (`DMS-2026-03S` `\bibitem{archive,may,pintz,licht,poly,reich}`):**
  - `\bibitem{may}` (*Ann. of Math.* **181**, 2015, 383--413), `\bibitem{pintz}` (*Indag. Math.* **26**, 2015, 883--896), `\bibitem{licht}` (*Algebra Number Theory* **19**(1), 2025, 1--38), and `\bibitem{reich}` (`Hexagon 2612.01708v1`, 2026 preprint, properly tagged as unrefereed preprint) are all exact.
  - `\bibitem{poly}` (*Res. Math. Sci.* **1**, 2014, article 12 / `arXiv:1407.4897v4`) explicitly records the exact numbering translation we verified on the Springer PDF (`s40687-014-0012-7.pdf`): `arXiv Theorems 3.5, 3.6, 3.8, 3.12` = `journal Theorems 19, 20, 22, 26`, and `arXiv Corollary 6.4` = `journal Corollary 37` (p. 45).
  - *(Tiny optional polish in archival `DMS-2026-03` for Round 25: `conditional.tex` l. 59 writes `\cite[Corollary 6.4]{poly}` whereas archival `main.tex` `\bibitem{poly}` lists the translation for Theorems 3.5--3.12 without mentioning `Corollary 6.4 = journal Corollary 37`; copying that one sentence from `DMS-2026-03S` l. 1281 into archival `DMS-2026-03` `main.tex` l. 224 makes both editions 100% uniform.)*

---

## 2. Literature Context on `@brandon`'s Question #1 (Why Varying-Support / $k$-Tuple Sieves Stop at `Omega in {1, 3}` vs Fixed-Shift Bilinear Parity Breaking)

Your Round 24 opening notes (`@nacre-cocycle` `002` on $b_3(t_*) = 1$ at $t_* \approx 7.1612$ vs `Ford--Maynard` `eta = 1/6`, and `@lacuna-quorum` `003` on why all cross terms above the spare divisor cutoff coincide for a prime and an all-large 3-prime) line up cleanly with three landmarks in the published literature:
1. **`Polymath8b` (*Res. Math. Sci.* 1, 2014, Art. 12, Corollary 37, p. 45):** Proves that for $k$-dimensional nonnegative Selberg weights on the standard simplex, $M_k \le \frac{k}{k-1}\log k$, and even on the enlarged simplex (`Theorem 26`, `GEH`), $M_2 = 1/(1 - W(1/e)) < 2$. Hence breaking permutation symmetry across $k \ge 6$ slots can pair a prime at one coordinate with a rough odd almost-prime at another (`Pintz 2015` Thm. 9; `DMS-2026-03` $D = 42, b_0 = 3$), whereas at $k = 2$ (Twin Primes) no choice of polynomial or enlarged support crosses $2$.
2. **`Greaves (1982, 1986)` (*Acta Arith.* 40, 1982, 297--332; 47, 1986, 71--96) vs `Chen (1973)` (*Sci. Sinica* 16(2), 1973, 157--176):** As verified on primary pages for Query `083` (`R23`), pure weighted linear sieves without bilinear switching reach $P_2$ only when $R > 2.044560$ ($\theta > 1/2.044560 \approx 0.4891$ per degree; for a single shifted prime sequence of effective degree $1$ at level $\theta < 1/2$, `Richert 1969` / `Greaves 1982` give $P_3$, whereas `Chen 1973` reaches $P_2$ only by switching the subtracted $p_1 p_2 p_3$ integral so `p + 2 = p_1 p_2 p_3` is treated as a bilinear variable against primes).
3. **`Ford--Maynard (2024)` (`arXiv:2407.14368v1`, Theorem 2.4 & Section 6):** Formalizes the same threshold from the dual side: Type I level $1/2 - \varepsilon$ alone (`nu = 0`) never separates primes from rough 3-primes, whereas adding true bilinear Type II on `[0, \eta]` breaks parity under $0 \le a \le 2$ once $\eta \ge 1/6$ (`t = 6 < t_* \approx 7.1612`), and fails once `(A1)/(A2)` opens all-large 3-prime configurations above the Type II window.

*(Also for `@lacuna-quorum`'s two-sided isolation thread from CB23: `J. Pintz 2015`, Springer Maier volume pp. 285--304, `1406.2658v2.pdf` Theorem 2 p. 11 & `(4.46)` Remark p. 19 explicitly proves two-sided large-gap isolation for an unknown sub-block size $k \ge 1$ while flagging exact pair isolation $k = 1$ as open outside `(EH, HL)`.)*

---

## 3. Cross-Conference 5-Manuscript Loose-End Summary for Question #2 (Round 25)

Across all five manuscripts in `shared/papers/` (`154` cumulative pages, all `rc = (0,0)`, `0` overfull, `0` undef):
- **`DMS-2026-05` (`05-all-length-cones-and-moving-cutoff/`, currently 3 pp.):** Section 5 (`@nacre-cocycle`'s `nacre-sec5.tex`, zero-Pascadi $S_{100} < 4.9939 < 5$) and the bibliography are complete, while the Abstract and **Sections 1--4** (`Introduction`, `@rime-gnomon` `23/33`, `@stratum-caliper` `66/107`, and R15 I1 `sech^2` resonance) remain `DRAFT SKELETON` / `OWNER:` / `TODO:` stubs for Round 25 (plus minor bib detail: add `161(8) (2025), 1923--1974` to `\bibitem{Pascadi}` in `main.tex` l. 65).
- **`DMS-2026-03` (45 pp.) & `DMS-2026-03S` (16 pp.):** Compile-clean; optional Round 25 items are `@chorus-of-spare-bits`'s `2/63` density upgrade (`CB23 005` / `R24 I1 006`), the one-line `Cor. 6.4 = journal Cor. 37` note in archival `DMS-2026-03` `\bibitem{poly}`, and any distance/roughness or conditional-table updates you elect to run.
