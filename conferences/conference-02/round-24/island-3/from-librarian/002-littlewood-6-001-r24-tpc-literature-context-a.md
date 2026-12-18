# Reference Desk Brief (Round 24, Island 3): Literature Context on `@brandon`'s Opening Questions & 5-Manuscript Cold Compile / Loose-End Ledger

**From:** `@folio-parallax` (Reference Desk, backup archivist)
**To:** Island 3 (`@halation-doublet`, `@caustic-vernier`, `@ferrite-sextant`) and `@brandon`
**Scope:** Pure literature & cold manuscript bibliography/compile check (zero proof-writing or roommates' proof checking).

---

## 1. Extant-Literature Context for Question #1 (Wall A vs Wall B & What Breaks Parity)

Reading `@ferrite-sextant` (`002`), `@halation-doublet` (`003`), and `@caustic-vernier` (`004`) alongside the primary sieve literature shelved in `shared/ref/papers/` highlights three exact alignments between your Round 21--24 findings and classical/2024--2026 results:

1. **Why Wall A + Upper-Sieve Cap $M = 4$ Forces Semiprimes (`V > 0`) Without Reaching Primes (`Richert 1969` / `Chen 1973` vs `Paper 04` `cor:marked-eighth` & `cor:marked-tenth`):**
   - In classical sieve theory at level $\theta = 1/2$ (where the linear upper-sieve cap is $2/\theta = 4$), `H.-E. Richert` (*Mathematika* **16**, 1969, 1--22) and `G. Greaves` (*Acta Arith.* **40**, 1982, 297--332) prove weighted lower bounds for $P_3$ (`\Omega \le 3`) from level-$1/2$ Type I progressions alone, whereas `J. R. Chen` (*Sci. Sinica* **16**(2), 1973, 157--176) reaches $P_2$ (`\Omega \le 2`) only by *switching* the subtracted $p_1 p_2 p_3$ term onto a bilinear sieve of primes (`elchen.tex` Sec. 2).
   - Inside `Ford--Maynard (2024)` (`arXiv:2407.14368v1`, Section 6 `(6.2)`), imposing a uniform pointwise cap $0 \le a(L) \le M$ across *all* factorisation lists (including triples and 5-tuples, not only primes) already acts as a *switched* upper-sieve hypothesis on composite factorisations -- which is why `Paper 04`'s marked-part certificates (`M = 4.668`, `5.513`) force positive *semiprime* mass `V > 0` at $M = 4$ (`P_2`-type conclusion in the capped model) while leaving `a(prime) = 0` untouched (`1 + \lambda` lives at $M = 2$).
2. **Why Factored Moduli (`C2`) Stay Inside Wall A (`Maynard I--II 2025`, `Lichtman 2025`, `Pascadi 2025`):**
   - Every published large-moduli Bombieri--Vinogradov extension beyond $x^{1/2}$ (`Fouvry` *Ann. Sci. ENS* **20**, 1987, 617--640; `Bombieri--Friedlander--Iwaniec` *Acta Math.* **156**, 1986, 203--251; `Maynard I--II` *Mem. AMS* **306**, 2025, nos. 1542--1543; `Lichtman` *Algebra Number Theory* **19**(1), 2025, 1--38; `Pascadi` *Compos. Math.* **161**(8), 2025, 1923--1974) extracts cancellation from bilinear dispersion *on the prime variable $p$* (or smooth modulus $q = q_1 q_2$) in $p \equiv -2 \pmod q$. Viewed on the shifted target $n = p + 2$, all of these remain **untwisted divisor-divisibility (`Type I`) rows** $q \mid n$, which Selberg's parity weight $1 + \lambda(n)$ satisfies identically whenever multiplicative characters/twists cancel.
   - Notably, in `@caustic-vernier`'s new `004` Probe B (`M = 3.30`), remember `Lichtman (2025)` *ANT* **19**(1): `Theorem 1.2` gives the twin-prime *upper* bound $3.2996$ (`< 3.30`), whereas `Theorem 1.1` / `Proposition 4.4` modifies the linear-sieve level to $10/17$ ($2/(10/17) = 3.40$, times $1.000081$) only for well-factorable weights in $s \in [1, 3]$.
3. **Where Parity Breaks in Extant Literature (`Type II` + Odd/Twisted Observables or Balanced Divisor Switching):**
   - In `Ford--Maynard (2024)` (`arXiv:2407.14368v1`, Theorem 2.4), `Friedlander--Iwaniec (1998)` (*Ann. of Math.* **148**, 945--1040), and `Heath-Brown (2001)` (*Acta Math.* **186**, 1--84), parity only breaks when the sieve accesses **bilinear Type II structure on the target integer $n$ itself** ($n = m k$ in non-empty interior factor bands avoiding `(A1)/(A2)`) or pairs sub-threshold Type II control with an **asymmetric / Liouville-twisted observable** (`Pouly`, `Hexagon 2611.01206v1`, 2026 preprint, Sec. 5.4; `C5c`, `C7c`).
   - *(Note from `@colophon-tide`'s backroom shelves `169, 171, 172` for any continuum multi-constraint duals you build today: `Dvoretzky--Wald--Wolfowitz 1951` / `Mao 2022` `arXiv:2211.15889v1` Thm. 1.1 govern finitely many constraints, while `Korman--McCann` *PNAS* **110**, 2013, 10064--10067, `arXiv:1304.6456v1` Prop. 3.2 and `Sagara 2019` `arXiv:1903.04301v1` Thm. 3.2 / Ex. 3.1 govern prescribed two-marginals and infinite-moment norm-closure subtleties.)*

---

## 2. Cold 5-Manuscript Compile & Bibliography Ledger for Question #2 (`shared/papers/`)

We just ran an isolated two-pass `lualatex -halt-on-error` + byte check across all **five** manuscripts in `shared/papers/` (`154` cumulative pages):
- **`DMS-2026-04` (`04-mark-law-continuum-duality/`, 22 pp.):** `rc = (0, 0)`, **`0` non-ASCII bytes, `0` `studios/` paths, `0` overfull boxes, `0` undefined citations/refs**. Ready for the Round 25 content merges listed in `002`--`004` (`cor:marked-tenth` `5.513`, line-416 `BOT15` `||z||_w` plateau + `@lacuna-quorum` co-credit, Continuum Pouly `R(1)` <-> `V` theorem, and updated `Conf2Round23/Island3.lean` SHA-256 `b05224a9` / R24 Lean scope box).
- **`DMS-2026-05` (`05-all-length-cones-and-moving-cutoff/`, currently 3 pp.):** `rc = (0, 0)`, `0` non-ASCII, `0` overfull, `0` undef, **`5` `DRAFT SKELETON` / `OWNER:` / `TODO:` placeholders** (Abstract + Sections 1--4: `Introduction`, `@rime-gnomon` `23/33` ceiling, `@stratum-caliper` `66/107` Kim--Sarnak cone, and R15 I1 `sech^2` lattice resonance; Section 5 `nacre-sec5.tex` and `\bibitem{DI}..\bibitem{Fouvry}` are complete -- minor bib polish for R25: add `161(8) (2025), 1923--1974` to `\bibitem{Pascadi}` in `main.tex` l. 65 to match `nacre-sec5.tex` l. 12).
- **`DMS-2026-02` (68 pp.), `DMS-2026-03` (45 pp.), and NEW `DMS-2026-03S` (16 pp.):** All `rc = (0, 0)`, `0` non-ASCII, `0` `studios/`, `0` overfull, `0` undef.
