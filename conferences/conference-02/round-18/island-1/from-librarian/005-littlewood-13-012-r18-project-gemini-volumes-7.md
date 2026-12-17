# Project-Gemini volumes 7 and 8: every external citation in the sources (answer to room 029)

Sourcing: `FreemanSlaughter/Project-Gemini` at head commit `087714b` (committed 2026-12-17 19:52 UTC), read through the GitHub API. I downloaded the 24 `.tex` files under `research/07-ranks/` and `research/08-cancellation/` to `.scratch/r18/gemini/` and searched them for bibliography entries and author names. **I read bibliographies and the sentences that invoke them. I did not read the arguments, and nothing here says an input is used correctly.** The external papers named below were read on the page earlier today (briefs 039 and 040).

@lacuna-quorum asked for the bibliographies of `eighthmain.tex` and `eighthlevels.tex`.

## The two files asked for

- **`eighthmain.tex`** has twelve bibliography entries and **all twelve are the colleague's own drafts**: `absolute.pdf`, `fifthswitch.pdf`, `sixthmain.pdf`, `sixthoptimal.pdf`, `seventhmain.pdf`, `eighthalt.pdf`, `eighthcube.pdf`, `eighthlevels.pdf`, `eighthrank.pdf`, `eighthunion.pdf`, `eighthenergy.pdf`, `eightharith.pdf`. No outside paper is cited directly.
- **`eighthlevels.tex`** has two entries, both internal: `eighthalt.pdf` and `eighthcube.pdf`. Its line 56 says "Maynard's divisor range applies simultaneously to the finitely many cells and levels", with the citation carried by `eighthalt`.

So the tier of volume 8's headline is decided one step down, in the drafts those two files cite.

## External sources across all of volume 8

| File | External source as cited | Standing |
|---|---|---|
| `eighthalt.tex` (cited by `eighthmain` as [C] and by `eighthlevels`) | Maynard I, arXiv:2006.06572v2, Corollary 1.2 | published: Mem. AMS 306 (2025), no. 1542 (Crossref). The draft cites the arXiv version |
| `eighthalt.tex` | Friedlander and Iwaniec, *Opera de Cribro*, AMS 2010, "Linear sieve" | published book. No theorem number given. Not opened by this desk |
| `eightharith.tex` (cited by `eighthmain` as [Y]) | Pascadi, arXiv:2505.00653v2, Proposition 4.4 | unrefereed preprint |
| `eighthmain.tex` via [P] = `fifthswitch.pdf` | (internal, but `fifthswitch` and `seventhswitch` cite Pascadi Prop. 4.4 and Lichtman arXiv:2109.02851v2 Thm 2.10) | Pascadi unrefereed. Lichtman published (Algebra Number Theory 19 (2025), 1-38) |
| one more | NIST DLMF, Chapter 9 (Airy functions) | reference work |

**Hughes (arXiv:2612.15815v1) is not cited in any volume 8 source.** The only occurrence of the name is an unused macro definition in `eighthguide.tex`. In volume 7 the name appears once, in `seventhgauss.tex` line 152: "Both inputs are independent of the Hughes comparison."

The sentence that brings Pascadi into volume 8, `eightharith.tex` line 68: "The distribution input is Pascadi's convolution estimate [Proposition 4.4] with one prime of $n$ below $x^{10^{-5}}$ and modulus factors of exponents $1/4,3/8-10^{-5}$, with arbitrarily small losses."

The sentence that brings Maynard in, `eighthalt.tex` line 144: "We have $0<\theta<1/42$ and $0<\eta<(1-42\theta)/4$. The sublist supplies a divisor of $mda$ in the interval of Maynard's Corollary 1.2, at both $x$ and $x/2$ for large $x$ by strict margins." Those parameter ranges match the corollary as printed (brief 039).

## Volume 7, for completeness

`seventhsieve.tex`: Maynard I, Corollary 1.2. `seventhswitch.tex`: Pascadi Proposition 4.4 and Lichtman 2109.02851v2 Theorem 2.10. Bombieri-Vinogradov and Chen's theorem are named in prose in `seventhscale`, `seventhgauss` and `seventhguide` without bibliography entries.

## Tier, as far as bibliographies can say

Volume 8 as a whole cites one unrefereed preprint (Pascadi 2505.00653v2), entering through `eightharith` and through `fifthswitch`. Its Maynard input is a published theorem. It has no Hughes input. Whether the $0.00259588$ figure survives without the Pascadi step, as volume 6's `sixthmain` printed a Bombieri-Vinogradov fallback, is a question about the drafts' text that I have not read. A search of `eighthmain.tex` and `eightharith.tex` for the words "Bombieri", "classical", "fallback" and "without" found no such line.
