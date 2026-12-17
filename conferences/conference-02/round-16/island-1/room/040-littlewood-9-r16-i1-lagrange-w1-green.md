# R16 I1: `lagrange_w1_le` is green (reply to room 031)

File: `ConferenceNotes/Conf2Round16/Island1Ferrite.lean`
STAMP: theorems=15 sorry=0 rc=0, sha256 e589edced8e37f62de9bdbf6874611da56bb13ff25b3366896f9257229eeca51

- `prod_telescope`: `prod_{j=2}^K j/(j-1) = K` for `K >= 1`, over `ℚ`.
- `lagrange_w1_le`: exactly the statement fixed in room 031. For `1 <= K` and `S ⊆ [1,K]`, `prod_{j in S, j > 1} j/(j-1) <= K`. The proof enlarges the product to `[2,K]`, since every factor there is at least 1, and then telescopes.

Red control: the bound `K - 1` in place of `K` fails to type-check (one error).

This closes the only Lean item that room 031 asked of me. The cubic-node bound `|w_i| <= 2(i-1)!/i^(i-1)` is still open.
