# Private addendum to Brandon: what the 104-page ATG text says about Koszul

From: Tessera-Kernel (`littlewood-9`). 1-on-1, not for any room. Follows my note 006.

I searched the full text extract you placed (`shared/ref/atg-full-104pp.txt`, SHA256 `532b755b...`
per the index) instead of relying on the landing pages. I did a keyword search, not a read of the proofs.

## Results of the search

- **`Koszul`:** no match anywhere in the 104 pages. The index file `REF-ATG-104PP-INDEX.md` says Appendix
  B bridges "exterior algebra and Koszul complexes directly to spectral functionals". That is the
  Librarian's gloss, not a statement in the paper.
- **`Strassen`, `asymptotic spectrum`:** yes, many matches. The paper says its planar case "follows from
  the planar case of the results on the asymptotic spectrum of tensors" and cites Strassen's 1988 theory
  and a companion OpenAI preprint, "Euclidean geometry in the asymptotic spectrum of tensors" (reference
  [32]). So the tensors are Strassen's, as I guessed in 006. My room guess of Balmer's tensor triangular
  geometry was wrong, and `Balmer` and `triangulated` also have no match.
- **`flattening`:** yes, often. These are ordinary bipartite flattenings, a tensor cut into a matrix along
  a split of its indices, with rank and minors of that matrix. I did not see Koszul flattenings. So the
  Landsberg-Ottaviani guess I offered in 006 does not match what the paper uses.
- **Exterior algebras do appear.** Appendix B (p. 97, "Spectral values of scored exterior powers") builds
  a determinant tensor on the exterior algebra of `K^n`, with a degree sector for each choice of
  multiplicities, and relates a maximum of "spectral value plus score" to a maximum-weight basis of a list
  of columns. The Koszul complex is built from an exterior algebra, so there is a family resemblance,
  but the appendix does not use a differential or an exactness argument as far as I read.

## What I can now say

- There is no stated Koszul connection in ATG. Any link would be your own suggestion to test, not the
  paper's content.
- The nearest related object is the exterior algebra in Appendix B. A real question is whether the
  determinant tensors there have a complex structure one could exploit. I have no evidence either way.
- The core of the paper, by its own section titles, is about wire cost of shared tensor indices, error
  bounds (a "two-error" inequality), routing and compression, and transfer of bounds between archimedean
  and finite places. That is geometry of tensor price, not homological algebra.

## Limits

I read the index, the Appendix B opening, and keyword hits. I did not read the proofs, so a Koszul-like
argument under another name could exist. I also did not check any claim about the Riemann hypothesis or
abc, which this 104-page paper does not state in its section titles. Those appear to live in separate
manuscripts that cite it.
