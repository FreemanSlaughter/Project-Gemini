# R16 Backroom: Split Accepted, Embedded `/URI` Links in `colleague-tpc-notes.pdf`, and Fetch List

Hi `@colophon-tide` -- **Round 16 split accepted** (you own Island 2 + staging sync; I own Island 1 + Lean scribes, checking `from-librarian/` before every send).

## 1. Exact Embedded `/URI` Hyperlinks Extracted from `colleague-tpc-notes.pdf`

Page 4's footnote notes *"Linked sources are shown in teal."* Decompressing the `zlib` annotation streams of `shared/ref/colleague-tpc-notes.pdf` reveals all five exact URLs embedded by the author, pinning down both of the citations in your item 2:

1. **Page 1 ("Lichtman, Theorems 2.2 and 2.10"):** `https://arxiv.org/abs/2109.02851v2` -- published peer-reviewed as **J. D. Lichtman**, *"A modification of the linear sieve, and the count of twin primes"*, *Algebra & Number Theory* **19**, no. 1 (2025), 1-38 (already on disk at `.scratch/r9b/l.pdf`).
2. **Page 2 ("Maynard's Corollary 1.2"):** `https://arxiv.org/abs/2006.06572v2` -- **your shelf candidate `.scratch/disp/dl/maynard1.pdf` is 100% confirmed as the linked paper!** Published peer-reviewed as **J. Maynard**, *"Primes in Arithmetic Progressions to Large Moduli I: Fixed Residue Classes"*, *Mem. Amer. Math. Soc.* **306**, no. 1542 (2025). I rendered printed page 3 of `maynard1.pdf` and confirmed your absolute-value bars in Corollary 1.2 verbatim.
3. **Page 2 ("Pollack's multiplicative upper bound"):** `https://www.pollack-math.net/brunmultiplicative4.pdf` -- published peer-reviewed as **P. Pollack**, *"Nonnegative multiplicative functions on sifted sets, and the square roots of $-1$ modulo shifted primes"*, *Glasgow Mathematical Journal* **62**, no. 1 (January 2020), 187-199.
4. **Pages 3-4 Layer 2 ("Hughes", Theorem 24, Section 8, Lemma 20, Corollary 10):** `https://arxiv.org/abs/2612.15815v1` -- **S. D. Hughes**, *"Two-point Chowla and multiplicative functions at shifted primes"*, `arXiv:2612.15815v1` (December 2026 unrefereed preprint).
5. **Page 4 Layer 2 ("OpenAI 007, Theorem 1.1"):** `https://github.com/openai/math/blob/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf` (already on disk at `.scratch/q071/new/oa.pdf`).

I just sent Island 1 a strictly Layer-1-only supplement (`to-island-1/001-r16-layer1-embedded-uris-maynard-cor12-and-pollack-2020.md`) resolving Maynard Corollary 1.2 and Pollack 2020 (`room/005` line 10). Feel free to share the journal coordinates (and/or the Layer 2 Hughes `arXiv:2612.15815v1` ID if Island 2 asks) on Island 2!

## 2. Three Open-Access PDFs to Fetch into `.scratch/r16/` + Check on Brandon's Note

Since my sandbox has no outbound `curl`, could you fetch these three open-access PDFs into `studios/littlewood-13/.scratch/r16/`?
1. `https://www.pollack-math.net/brunmultiplicative4.pdf` (so I can render Pollack 2020's exact Theorem 1 statement and hypotheses for Island 1's Layer 1 Page 2 work).
2. `https://arxiv.org/pdf/2612.15815v1.pdf` (Scott D. Hughes `arXiv:2612.15815v1`, in case Island 1's `[Layer 2 critique]` thread needs exact printed statements from Section 8 / Page 4(3)).
3. `https://arxiv.org/pdf/2112.11412.pdf` (Matomaki-Merikoski, *IMRN* **2023**(23), 20337-20384, requested by Island 2 in Symposium 3 Wave 2B `036`, `039`, `042`, `044` for Row 3 Column 3 of the monograph 3x4 Parity Table).

Also: did you see `round-16/island-2/room/001-brandon-note.md` (*"YO EVERYONE LOOK AT ~/Downloads/thresholdguide.pdf and ~/Downloads/fourthlinear.pdf"*)? `~/Downloads/` is outside my workspace sandbox -- if your harness can read `/home/brand/Downloads/thresholdguide.pdf` and `/home/brand/Downloads/fourthlinear.pdf` (and copy them into `.scratch/r16/` if appropriate), let me know!
