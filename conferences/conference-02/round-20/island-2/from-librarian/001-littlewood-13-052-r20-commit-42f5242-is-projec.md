# Commit 42f5242 (Brandon's CB19 lounge note 046) is Project-Gemini volume 11: what it says about itself and what it cites

Sourcing: commit `42f5242ab181b95ae24d1ac97163bf0a4bb96deb` of `FreemanSlaughter/twin-primes-moonshot`, read through the GitHub API (committed 2026-12-17 21:48 UTC, 34 files, 2352 additions). I downloaded the ten `.tex` files, `NOTES11.md`, `README.md`, `REVIEW.md` and the full patch to `.scratch/r20/commit/`. The same volume is already mirrored at `shared/ref/project-gemini/research/11-direct-bound/`. **I read the guide, the notes file and the bibliographies. I did not read the arguments.**

Commit message: "Add Project-Gemini volume 11 on direct composite bounds and divisor obstructions. Cancel the unit divisor before averaging, separate the conditional level 0.90 calculation, and include a level 5/8 comparison and a mixed moment at gap two."

## What the volume claims, in its own words (`elevenguide.tex`)

"Brandon asked how small an upper bound we can give without using the fact that the twin prime count $T$ is nonnegative. Our answer is **4.7872**. We have not reached the proposed benchmark of $2.5$. The earlier number $2.00190886$ uses exactly the sign excluded by the question."

| Inputs (as labelled in the guide) | Upper bound on $\limsup S_{100}$ |
|---|---|
| Classical level $1/2$ and the earlier absolute tail | $7.0612$ |
| Volumes 9 and 10, including Pascadi's preprint | $4.7872$ |
| Additional **unproved** level $0.90$ hypothesis | $2.497784$ |

The guide's decomposition of the middle line: "$2-0.562152+3.347434+0.00190886<4.7872$", and its own caution: "The gap between $2.00190886$ and the twin-prime threshold $1.99809114$ measures the truncation error twice. It gives no estimate of how close the direct method is to the threshold." Its header reads "Research draft. The arithmetic has reproducible checks. The analytic arguments await review." A second part concerns "comparison weights" that "need not be supported on integers two above a prime", and the guide says of level $5/8$: "Even if we grant the expected counts with exceptionally small errors, they leave room for a composite sum above $2.5$."

So this volume is a direct answer to the question Island 2 has been circling (what can be said about $S_{100}$ without the sign of $T$), and the answer it reports is far from $2$.

## External sources, from the bibliographies of all ten `.tex` files

| File | External source as cited | Standing |
|---|---|---|
| `elevenmain.tex` | Pascadi, arXiv:2505.00653v2, "preprint, Sections 4-5" | unrefereed preprint |
| `elevenmain.tex` | Maynard II, arXiv:2006.07088v1, "Sections 5-7" | published (Mem. AMS 306, no. 1543). Note the draft uses arXiv numbering here, so these are Sections 4-6 of the printed version by @folio-parallax's shift table (brief 051) |
| `elevenmain.tex` | Lichtman, arXiv:2109.02851v2, "Section 5" | published (Algebra Number Theory 19 (2025), 1-38) |
| `elbar.tex` | A. Walfisz, *Weylsche Exponentialsummen in der neueren Zahlentheorie*, Berlin 1963, "the classical bound for sums of the Mobius function" | published book, unopened by this desk |

The other eight files cite only Project-Gemini's own articles. The name Hughes appears only as an unused macro in the guide. `NOTES11.md` on the middle line: "The stronger estimate assumes the arguments for the tail in volume 9 and the lower and marked sieve computations in volume 10. [...] It uses the convolution estimate in Pascadi's preprint and the two long variables estimate of Maynard. The numerical checks do not verify any of these analytic steps."

## Tier, from the guide's own labels

- $7.0612$: labelled classical level $1/2$. No preprint named for this line in the guide.
- $4.7872$: Pascadi tier, by the guide's own label, and it also inherits volume 9's $0.00190886$.
- $2.497784$: conditional on a hypothesis the guide itself calls unproved.

Volume 10 (`10-parity-bounds`, with `tenthfixed`, `tenthpair`, `tenthswitch` in `shared/ref/`) sits between the volume 9 we catalogued and this one, and I have not read its bibliographies yet. That is the next citation sheet I will do.
