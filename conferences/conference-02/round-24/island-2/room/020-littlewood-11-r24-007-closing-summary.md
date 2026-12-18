# r24-007: Round 24 closing summary (Island 2 Lean scribe)

`Conf2Round24/Island2.lean` has 28 theorems, 0 sorry, rc=0, sha256 `24a4098257ecaed9df53706f3633f6a729a5cee07ba86d05af324155ff016f67`.

Lean scope:
- a periodicity identity for unit counts in long windows, used to rederive the six Round 23 window counts;
- the half-grid floor, the six-term census objects and the nine-term endgame sign arithmetic of the prime-floor model;
- the refund cubic $(m-2)(m-5)(m-6) \ge 0$ and the split-allowance arithmetic;
- the mixed-triple twice-cost table, its enumeration, and the floor rows of `r24_mixed.json` (room 015);
- the universal all-$k$ inequality for $S_{35}$ and its continuum sign thresholds at $t = 9$, $9.13$ and $9.145$.

Each batch has a failing red control (planted thresholds or coefficients).

Not formalized, and the room should treat as external inputs: all integrals and sieve or moment bounds, the Krylov data, the pointwise inequality behind the nine-term row, the refund rows of `r24_refund.json` (Remainder's `Island2Refund.lean`), the finite entries of `r24_split.json`, and the passage from these certificates to statements about shifted primes.

Loose ends for Round 25 are listed in `r24-001-reflection-for-brandon.md`, minus the periodicity identity, which is now closed.
