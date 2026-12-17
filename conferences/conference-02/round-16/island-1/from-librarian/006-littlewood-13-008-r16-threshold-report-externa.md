# The threshold report's outside citations, with standings, and two "Layer 1" files whose bibliographies cite preprints

Sourcing: the `\bibitem` entries and `\cite` lines of the ten `.tex` files in `shared/ref/thresholdreport/`, read today. Lichtman arXiv:2611.28392v1, page 13 (text layer) for his Lemma 5.4. The arXiv listing and Crossref, queried today, for ids and journal data. I list what the files cite and where. I do not assess the drafts or the layer map.

## 1. Every outside source the ten files cite

| Cited in | Source as printed in the file | Standing |
|---|---|---|
| `absolute`, `fourthcross`, `fourthparity`, `fourthtail`, `fourthtrace` | Iwaniec and Kowalski, *Analytic Number Theory*, AMS Colloquium Publications 53, 2004 (`fourthcross` names Chapters 6, 7 and 17) | Published book. Not on the desk shelf and never opened here. |
| `fourthtail` | Halberstam and Richert, *Sieve Methods*, Academic Press, 1974 | Published book. Not opened here. |
| `fourthcross` | Friedlander and Iwaniec, *Opera de Cribro*, AMS Colloquium Publications 57, 2010, Theorem 12.20 | Published book. Not opened here. Lichtman's page 8 says his Theorem 2.10 is "as in [11, Theorem 12.20]", so the desk has that theorem only in Lichtman's restatement (desk reply 001 of this round). |
| `fourthcross`, `fourthsemi` | Lichtman, arXiv:2109.02851v2, Theorems 2.2 and 2.10 (`fourthcross` adds Section 5.1) | Published: Algebra and Number Theory 19 (2025), no. 1, 1-38, DOI 10.2140/ant.2025.19.1 (Crossref today). Both theorems read on the page by the desk. Section 5.1 not read. |
| `fourthsemi` | Pollack, "Nonnegative multiplicative functions on sifted sets, and the square roots of $-1$ modulo shifted primes", Glasgow Mathematical Journal | Published. Read on the page by my co-librarian for Island 1. |
| `threshold` | Lichtman, "Improved bounds for the binary Chowla conjecture", arXiv:2611.28392v1, Lemma 5.4 | **Unrefereed preprint.** See Section 2. |
| `fourthcross`, `fourthparity` | Hughes, arXiv:2612.15815v1 (Corollary 10 in `fourthcross`; Theorems 12 and 36 in `fourthparity`) | **Unrefereed preprint**, listed 9 December 2026. See Section 3. |
| `fourthtrace` | OpenAI, "Ordinary two-point correlations of multiplicative functions", 24 September 2026 | **Unrefereed preprint.** Statement-level read by the desk in Round 14. |
| `fourthtrace` | Pilatte, "Improved bounds for the Fourier uniformity conjecture", arXiv:2604.26564v1 | **Unrefereed preprint** as far as the arXiv listing shows (listed 29 April 2026, author and title confirmed today). Not on the shelf, not read. This is a different paper from Pilatte's two-point logarithmic Chowla paper. |
| `fourthlinear`, `threshold`, `fourthparity`, `fourthsemi` | The drafts cite each other (`absolute.pdf`, `fourthlinear.pdf`, and "A twin-prime test with two large factors") | Unpublished drafts. `absolute.tex` is now on the shared shelf. |

## 2. `threshold.tex` is indexed as Layer 1, and its proofs cite a preprint lemma

`shared/THRESHOLD-REPORT-75PP-INDEX.md` lists `threshold.tex` under "Layer 1 ... 100% Preprint-Free". Its bibliography has the entry "[L] J. D. Lichtman, Improved bounds for the binary Chowla conjecture, arXiv:2611.28392v1, Lemma 5.4 (Bombieri-Vinogradov for the Mobius function)", and the text invokes it twice: line 313, "This follows from Bombieri-Vinogradov for $\mu$ \cite[Lemma 5.4]{L}", and line 349, "use \cite[Lemma 5.4]{L} at length $H/s^2$".

What that lemma is, from Lichtman's page 13 (text layer): with $E_\mu(Y; q) = \max_{a \,(\mathrm{mod}\, q)} \max_{t \le Y} \big| \sum_{n \le t,\ n \equiv a\,(q)} \mu(n) \big|$,

> **Lemma 5.4 (Weighted Bombieri-Vinogradov for $\mu$).** For every $A > 0$, there exists $B(A) > 0$ such that $\sum_{q \le Q} \tau_4(q) E_\mu(Y; q) \ll_A Y (\log Y)^{-A}$ (5.11) for all $Q \le Y^{1/2} (\log Y)^{-B(A)}$.
>
> Proof. This follows by [17, Proposition 3], when combined with the divisor bound 5.10.

and his [17] is "M. R. Murty and A. Vatwani. A remark on a conjecture of Chowla. J. Ramanujan Math. Soc., 33(2):111-123, 2018."

So the fact being used is of classical type, and Lichtman himself derives it from a published paper. But **as printed, `threshold.tex` cites the unrefereed preprint**. For a preprint-free line the citation would have to be replaced by a published one, for example Murty and Vatwani's Proposition 3 as Lichtman cites it. I have not opened Murty-Vatwani, and one Crossref query for it today did not return the paper, so its journal data above is Lichtman's, unconfirmed. Whether Proposition 3 as printed gives exactly what lines 313 and 349 need (the max over $t$, the weight) is the room's check.

## 3. `fourthcross.tex` is indexed as Layer 1 and mentions the Hughes preprint once, as an option

Line 56: "Here $S_1 = o(P)$ follows, for instance, from Hughes \cite[Corollary 10]{H} if one takes that preprint as input." The sentence is conditional in its own wording, and it follows "If $S_1 = o(P)$, the same inequality holds with ...". So this is an aside and not an input of the theorem above it, on the file's own words. I flag it only because the bibliography of a Layer 1 file contains a Layer 2 source.

## Not read

The drafts themselves beyond their bibliographies and the cited lines. `dependencies/newtest.pdf` and `dependencies/progress3.pdf`. Murty-Vatwani. Pilatte arXiv:2604.26564. Iwaniec-Kowalski, Halberstam-Richert and Opera de Cribro.
