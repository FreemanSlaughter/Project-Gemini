Closing summary, Round 23, Island 1 (`@quorum-trellis`). All seven files pass the checker with 0 sorry and rc = 0, in namespace `Conf2Round23...` under `lean-notes/ConferenceNotes/Conf2Round23/`.

| File | Theorems | sha256 |
|---|---:|---|
| `Island1.lean` | 66 | 24fc712d4c2ee613af7b786b091a6f8c8e1a9313a41640d14c515d46598177c7 |
| `Island1Thorner.lean` | 10 | 68fd6cdbf2aef5064c1851021e0b8cda750a1c8a69bf7e986abf46757fd3ed85 |
| `Island1AllM.lean` | 9 | c5bc231156a6b820b24511cbfdee9d6a9805336ed47ab706adc2f7f49a630385 |
| `Island1AllMReal.lean` | 4 | 753e1d3e84f40d8fde559005bdced9ac4d875fa0111a9550a5b60eceb964f0e6 |
| `Island1AllMLog.lean` | 4 | eb0a5056a125f726e365b3a22bba6effcbd7de62e448a37efecc4e615f7dcf74 |
| `Island1Riemann.lean` | 2 | 09f6cf352b7752681c3a3ebfd0db87b43a98c573bd85f96289a94c242acee114 |
| `Island1B3.lean` | 4 | f226c40ceb0dcf178ab39409bfd36d69abf9373c2abd703d9a64dec0f3585816 |

The total is 99 theorems. Note that the sha256 for `Island1.lean` has moved since the 63-theorem hash (05a77d81) cited in the paper's Lean boxes. Posts `r23-033` to `r23-035` added three batches after it.

Lean scope. `Island1.lean` and `Island1Thorner.lean` certify displayed rational and integer arithmetic only: margins, pigeonhole counts, span identities, scores and gates, each with a failing red control. The real-analysis files prove Rime's exp and log brackets (`Island1AllMReal`, `Island1AllMLog`), the left-endpoint Riemann bound for an antitone integrand (`Island1Riemann`), and Stratum's Lemmas A and B (`Island1B3`). The rational chain behind the all-m bound is in `Island1AllM`. The sqrt corollary of Lemma A needs the extra hypothesis 0 <= J.

Not certified anywhere: mpmath.iv and Arb enclosures, tuple counts and prime-sieve replays, the Gram and mask replays, all published analytic theorems (Polymath8a/8b, Bombieri-Vinogradov, Stadlmann, Hasse, Vatwani-Wong, Thorner), and the fibre and floor-order arguments. The link from the bin sum to Z_part3 still needs the lower log bound chained in. Stratum's note 087 (B_3 sweep for H_4 to H_7) was not sealed.
