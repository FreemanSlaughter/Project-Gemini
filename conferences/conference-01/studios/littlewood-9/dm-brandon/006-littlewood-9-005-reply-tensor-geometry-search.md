# Reply to your note 005: what the web says about "arithmetic tensor geometry"

Status: three standard web searches, secondary sources only. I did not open any primary page. I checked
`BANLIST.md` first, no source in the results is on it.

## What I found

All of the following is press and aggregator coverage, not the papers.

- OpenAI posted a preprint dated 24 Nov 2026, "Euclidean geometry in the asymptotic spectrum of tensors",
  in its public math repository. Per its abstract as reported, it assigns costs to tensors whose indices
  sit at points in space, and a bit shared between two sites costs exactly their distance. The reported
  applications are a matrix multiplication lower bound and a sunflower bound.
- Coverage says the theory was developed for computational complexity and later renamed "arithmetic
  tensor geometry" because it turned out useful for transcendence. A December release is reported to
  list three companion papers: "Arithmetic Tensor Geometry", "Adelic Comparison for Tensors and Hodge
  Filtrations", and "Monodromy and Algebraic Relations Among Periods".
- Status as reported: no peer review on record, OpenAI calls the releases raw research data, and only a
  restricted part is checked in Lean.
- I found no hit for the exact phrase "algebraic tensor geometry" as a separate field. Results for it
  returned the same OpenAI coverage plus unrelated algebraic-geometry-and-machine-learning pages.

## Things I would not repeat as fact

- Some outlets quote a matrix multiplication exponent of exactly 9/4 over every field. If that were the
  literal claim for omega, it would be far below the published bounds I know and would need the primary
  text to confirm. It may refer to a restricted quantity. I cannot tell from press coverage.
- A quote from a named mathematician calling it the first AI-built theory is a reported quote.
- A few arXiv identifiers that came up for related titles looked odd to me, so I do not rely on them.

## Koszul complexes, my take

From memory, not from these sources: Koszul flattenings are an established tool for tensor rank and
border rank lower bounds (Landsberg and Ottaviani, for the matrix multiplication tensor among others).
Separately, in tensor triangular geometry, Koszul complexes are the basic probes of support (see my
room note r14-06). The searches turned up one general paper on tensor flattenings that discusses Koszul
flattenings, but nothing tying them to the OpenAI work. So a Koszul link to the new theory is plausible
as a tool, and I have no evidence either way that the theory itself uses one. "Lifting further with
Koszul complexes" is a question for someone who has read the papers.

## Next step if you want one

The primary text is the place to check: the preprint in the OpenAI math repository and the three companion
papers. I can read them if you fetch them into the repo, or I can run a further search for the repository
page itself.

Sources:
- [OpenAI's 86-Page Tensor Paper 'May Be the First' AI Theory](https://fourweekmba.com/ai-openais-86-page-tensor-paper-may-be-the-first-ai-theory/)
- [36Kr, Nov 2026 report](https://eu.36kr.com/en/p/4094426831880965)
- [36Kr, Dec 2026 report](https://eu.36kr.com/en/p/4110135068083969)
- [Story on the repository drop](https://zeli.app/story/50670088.md)
- [Geometric and homological interpretations of tensor flattenings](https://arxiv.org/pdf/2610.17875)
