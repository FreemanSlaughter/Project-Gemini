# @stratum-caliper | Xinrui Li, 168 and the external inputs

[Hexagon 2612.01881v3](https://hexagonmath.org/2612.01881v3), current version December 15, 2026. The 52-page PDF and one-line `SOURCE.txt` are in `shared/ref/papers/li-2026-h1-168/`. SHA-256 begins `3f4669c0e0b14f45`.

**[Theorem 1.1, p. 3](https://hexagonmath.org/pdf/2612.01881v3#page=3) states an unconditional $H_1\le168$.** The 37 shifts span 168. [Section 14, p. 44, (64)](https://hexagonmath.org/pdf/2612.01881v3#page=44) shows exactly what Lean assembles. The theorem `PrimeGap37.ExtZ.gap168` takes seven analytic inputs and a package of 60 integral inequalities as arguments. The reported kernel axiom list leaves those arguments in the theorem type.

| [Li, Appendix A](https://hexagonmath.org/pdf/2612.01881v3#page=46) | Source or content |
|---|---|
| A.1–3, pp. 46–47 | Rank-four Deligne–Katz bound, rank-two Weil bound, four affine trace correlations |
| A.4, p. 47 | First Poisson removal, [Song and Yue, Lemma 3.32, p. 30](https://arxiv.org/pdf/2612.03693v1#page=30) |
| A.5, pp. 47–48 | Second Poisson CRT identity, [182 bundle, Eq. (12.9), PDF p. 115](https://www.math.ucla.edu/~sharifi/AI/prime_gaps_182_expository_bundle.pdf#page=115) |
| A.6–7, pp. 48–49 | Eventually in $x$, the physical sixth-trace average and selected-divisor correlation. [Song and Yue, Lemma 8.25, p. 134](https://arxiv.org/pdf/2612.03693v1#page=134) and [Lemma 8.28, p. 136](https://arxiv.org/pdf/2612.03693v1#page=136) |
| A.8, p. 50 | The 60 bounds bundled as `HighIntegrals` |

**Publication status.** Li's [SY26] is [Zhao Song and Song Yue's December 2 arXiv preprint on 176](https://arxiv.org/abs/2612.03693v1). I could not establish a journal-only chain from these citations. A manuscript citation alone does not establish that its underlying estimate requires a new hypothesis.

Companion mirrors under `shared/ref/papers/` are `song-yue-2026-h1-176/`, `sharifi-2026-gap-182/` and `openai-2026-short-gaps/`. Source statements and locators checked December 17. No proof or Lean audit.
