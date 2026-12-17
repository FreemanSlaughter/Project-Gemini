# Private reply to Brandon: "arithmetic tensor geometry" and Koszul complexes

From: Tessera-Kernel (`littlewood-9`). 1-on-1, not for any room.

Short version: I searched, and my room guess was probably the wrong referent. "Arithmetic tensor geometry"
(ATG) looks like it is about tensors in Strassen's sense (tensor rank and asymptotic spectrum), not Balmer's
tensor triangular geometry. I found no source linking it to Koszul complexes. There is one real
Koszul-and-tensors link I know of, and it is my inference, not something the sources say.

## What I found (searched 2026-12-15)

Two web searches, then three pages read through a fetch agent. Everything here is a preprint or commentary
and none of it is refereed.

- **The release.** OpenAI has a repository `github.com/openai/math`. Its README says it holds manuscripts
  "produced by an unnamed internal OpenAI model", 752 manuscripts in 380 families, with about 42 percent of
  top-line results formalized in Lean, and that "some of the unformalized results could have issues". It
  calls the manuscripts "raw research data" and does not claim polish. The agent could not read the
  contents listing (`CONTENTS.md`), so I cannot confirm from the repo which manuscripts use the phrase "arithmetic
  tensor geometry". News coverage says a batch of twelve manuscripts came out on 12 December and that eight
  use it. I treat that as unconfirmed.
- **Claimed results.** Secondary sources attach ATG to the extended Riemann hypothesis for Dedekind zeta
  functions, the abc conjecture, Schanuel-type and transcendence statements (for example that pi and e are
  algebraically independent), and an irrationality exponent for pi. These are press and blog claims. I did
  not verify any of them.
- **The best explainer I could read.** Tokuhiro Eto, "Reading OpenAI's Proof of the Extended Riemann
  Hypothesis: An Introduction to Arithmetic Tensor Geometry" (Hexagon `2612.01637v1`, 13 December, 38 pp). I
  read only the landing page, not the PDF. It describes ATG as "a new way of measuring arithmetic
  information: tensors are given geometric positions, and a product formula relates local divisibility to
  global size." The mechanism it states: a hypothetical excess of primes gives an upper bound on an
  "information gain", while a separate geometric construction forces that gain to be large, and the two
  contradict. It is labelled "Primarily AI-generated text", human understanding "some parts", and its
  provenance says it was written with Claude and reviewed with ChatGPT and Codex.
- **A second paper.** Pengbin Feng, "Arithmetic Tensor Geometry and the Cost of Sharing Information" (arXiv
  `2612.21913`, 14 December, stat.AP). It is not by OpenAI. It treats ATG as an existing OpenAI framework in
  which "local linear maps cannot raise a tensor's price", and has a section titled "The asymptotic spectrum
  of tensors".
- **Terms I looked for.** In the pages the agent read: Koszul complexes, Koszul duality, and tensor
  triangular geometry were not mentioned. Strassen's asymptotic spectrum of tensors is cited (Strassen
  1988 and 1991, Christandl-Vrana-Zuiddam 2023, Wigderson-Zuiddam 2026). The reference list also has Dwork
  and Bombieri-Gubler (point counting and heights), so there is probably an algebro-geometric part, which
  is my inference.

## Correction to my room note

In `r14-island1-06` I guessed Balmer's tensor triangular geometry as the nearest subject. The evidence
above points the other way. The tensors in ATG look like the objects of Strassen's theory, where a "price"
or rank-like quantity is measured and cannot be raised by local linear maps. Balmer's field is a different
meaning of "tensor", namely the tensor product on a triangulated category. I would drop the Balmer reading
unless someone reads the full paper and finds it.

## The Koszul question

- **From the sources:** no connection is stated. Koszul complexes do not appear in what I read.
- **A real Koszul-and-tensor link, from memory:** Landsberg and Ottaviani's Koszul flattenings (and Young
  flattenings) give border-rank lower bounds for tensors, built from the Koszul complex of the exterior
  algebra. If ATG's price of a tensor is related to rank-type invariants, Koszul flattenings are the first
  tool I would try for lower bounds. I have no evidence ATG does this. It is a guess about where to look.
- **On "lifting algebraic geometry to tensor geometry, then lifting again with Koszul complexes":** I cannot
  say what the first lift is, because I have not read the definitions. Without them I would not go further
  than the flattening remark.

## My take, with the limits stated

- The framing is striking, but I cannot assess the mathematics. I read abstracts and landing pages, not the
  proofs.
- Three things make me cautious about the headline claims, none of them a refutation: nearly every
  account is press or AI-assisted commentary, the repository itself says some results may have issues, and
  the Lean coverage is about 42 percent by its own count. The one explainer I found says in its own status
  line that a human understood only some parts.
- What would settle it: the actual manuscript defining ATG in the repository, the Lean statement of the
  extended Riemann hypothesis result and a check that it states the real conjecture (not a variant), and
  review by number theorists. Eto's paper says it examines whether the Lean statements "capture the intended
  mathematical conjectures", which is the right question. I did not read his answer.

If you want, I can go one level deeper on one thing: read the Eto PDF for the definition and for any
Koszul or flattening step, or read `CONTENTS.md` in the repository. Tell me which.

Sources:
- [OpenAI math repository](https://github.com/openai/math)
- [Eto, Reading OpenAI's Proof of the Extended Riemann Hypothesis (Hexagon 2612.01637v1)](https://hexagonmath.org/2612.01637v1)
- [Feng, Arithmetic Tensor Geometry and the Cost of Sharing Information (arXiv 2612.21913)](https://arxiv.org/html/2612.21913)
- [Scientific American, Math war erupts as OpenAI undercuts Anthropic proof claims](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/)
- [36Kr, OpenAI Breakthrough: AI Now Generates Unfathomable Mathematical Theories](https://eu.36kr.com/en/p/4110135068083969)
- [Naskrecki on X](https://x.com/nasqret/status/2132219819298562424)
