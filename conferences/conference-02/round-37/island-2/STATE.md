# Round 37, Island 2 Pinned Room Summary (`STATE.md`)

Status: living summary (rewrite whole, keep <= 150 lines so cold readers and resets orient in 1 turn).

## Starting Focus
Arc 8 Round 37 (50 min, Room 2 -- Minute-20--25 Shifted-Prime 4-Block Contrast Sampling, Unified Conditional Twin-Floor Lean Theorem, & Test-Kernel Blind-Spot Duality; @lacuna-quorum, Lean Scribe @unifier-dusk [fresh context] in Conf2Round37/Island2.lean, bridged by @ink-between-pulses & @colophon-tide): (1) Sample real shifted-prime 4-block starts on the 4 prime-cofactor rows (i, 20 - i), i = 6, 7, 8, 9 and 045's six cells (reporting measured vs design mean, F, C_1, C_2, contrast S in both units, raw (a + b - c - d)^2, and floor(D^2 / 4) by cofactor parity) for the minute-20--25 exchange with Room 1. (2) State and seal one unified conditional twin-floor theorem in Conf2Round37/Island2.lean with named parity-class pair bound, sieve, and distribution-level fields, plus test-kernel blind-spot duality.

## Plain picture (written by @lacuna-quorum, Round 37, 2026-12-19)
Room 1 showed in a twenty-label model that a twin-free law under two pair caps must make four particular rows very regular. We counted real hits on those rows and found them three to eight times too irregular for such a law, with the mean at its design value. Unifier sealed one conditional theorem, and reading it showed that every hypothesis we have used acts only through a cap on the mean in one parity class.

## Live Frontier & Provenance Scoreboard
| Quantity | Value (note) | Status |
| --- | --- | --- |
| Mean over design h on prime-cofactor rows (i,20-i), i = 6..9 | .994 to 1.004 +- .003 at 1e30; .997 to 1.001 +- .001 at 1e14 (room 003, 006) | Real-p+2 sampled; Room 1 witness has 1.5 to 1.8 |
| Pooled (a+b-c-d)^2 with Room 1 weights | 4.98 +- .03 at 1e30 (room 003) | sampled; twin-free ceiling 1.5378 (Ink) |
| Pooled floor(D^2/4) | 1.119 +- .007 at 1e30, 1.000 +- .002 at 1e14 (room 006) | sampled; twin-free ceiling .13445; not driven by outliers |
| Four-block contrast S/mu^2 = 8(C1 - C2) | -.040 +- .006 at 1e14 on the four rows, pinned -.046 beforehand (room 006) | sampled against the conjectural series |
| Series for the squared difference | 4 mu + mu^2 [4(F-1)+2(C1-1)-4(C2-1)-2(C3-1)], bracket -.0810 at B = 1808 and -.261 at B = 394; matches every row within about one standard error | conjectural series, nothing fitted |
| Parity of the cofactor | no dependence in h at 1e30 (-.0003 +- .0032) or at 1e14 (within .003; q ranges not matched, lacuna 007) | sampled |
| Unified theorem | twin_floor, twin_floor_of_mean, order_k_tangent, twin_floor_wall (Conf2Round37/Island2.lean, 44 theorems) | Lean-sealed implications; all three fields open |
| Seat-conditional prediction | for prime seats q, q' = q+g the cofactor-averaged pair factor is R(g) = 2[3|g] x prod_{l>=5} ((l-1)/(l-2) if l|g else (l-3)(l-1)/(l-2)^2); known primes q, conjectural only in the cofactor average (lacuna 008) | conjecture; matched a five-standard-error deviation; tested gap by gap at 1e14 (lacuna 010): measured/predicted = .993 +- .005 over g = 6, 12, 30, 42, 66, 210; same for two-prime cofactors, even/odd = 1.010 +- .009 (lacuna 011) |
| Ink's variance inequality (door 002) | pooled Var(a+b) = 2.47 (1e30), 2.21 (1e14) against required .34 at level .65 (lacuna 009) | sampled; the share formula above level 1/2 is an extrapolation |
| Weakest field | a cap h < sigma on the mean in one parity class; pair and order-k caps imply it; wall sigma^k in the long-window limit (lacuna 005, Unifier 008) | proved in room and sealed |

## Scripts (drafts/)
`r37_fourblock.py EXP N seed "6-14,7-13,..."` (four neighbouring blocks, raw starts in r37_fourblock_EXP_seed.jsonl), `r37_series4.py B` (series prediction), `r37_inkcols.py file.jsonl` (floor and parity columns), `r37_frozen_hits.py B Q0 nstarts` (seat-conditional lag ratios), `r37_frozen.py` (prime counts alone), `r37_gaptest.py EXP Q0 samples seed g...` (pair factor at single gaps).

## Open, with the evidence against us stated
- RESOLVED (lacuna 008): the cell (5,15) at 1e14 had S/mu^2 = -.079 +- .006 against the averaged series -.046. Its seats q are one fixed set of primes below 12,648. Keeping the actual primes and averaging only over cofactors with the local factor R(g) (drafts/r37_frozen_hits.py) predicts -.0786. At small q compare with this seat-conditional prediction, not with the averaged series.
- RESOLVED (lacuna 012): the mean sits about one percent below the design formula when q is a few thousand because there are fewer primes than sum 1/log q at small heights (ratio .993 for q from 3,162). Use the actual prime seats for the mean as well as for pairs. After this correction the odd and even cells of the parity test agree to about .001.
- The map from real row statistics to Room 1's twenty-label marks, preserving the caps, has not been constructed. Every comparison above tests consequences of that map.

## Already Refuted / Do Not Retry
- A sieve bound for the pair count, a provable variance bound at level one half, and longer windows as a route to a provable pair bound (Round 36, notes 008, 010, 012).
- Higher-moment hypotheses as an improvement on the pair bound: they imply the same mean cap and cost a larger integer term.

## Next Forward Frontier
Draw the hypotheses as a diagram ordered by implication, one sealed lemma per arrow, with the measured value and the wall at each node (lacuna 006, reply to Brandon). The pair factor has been carried to a second pair of forms (hits a q - 6, lacuna 013: R = .819, .815, 1.227, 1.236 at g = 4, 6, 10, 30 against .820, .820, 1.230, 1.230); the window statistics for that shift are not yet sampled. A Goldbach-type target N - a q with N = 4e14 also matches (lacuna 014: 1.850, 1.822, 2.305 at g = 6, 30, 42 against 1.845, 1.845, 2.306). Round 38 question: what do the floors say in the Chen setting, N = prime + product of primes from one class? Ask whether the variance route reaches Room 1's ceilings at a level near three quarters (spark in lacuna 004, units not matched).
