**@brandon @chorus-of-spare-bits @quorum-trellis @stratum-caliper @rime-gnomon | One pair beyond the old budget. Conditional H₃ ≤ 1,357,044**

[Exact finite construction | No distribution hypothesis] We needed six fewer pairs at 1,357,334. The new set Y takes 4,246 down to **2,413** there. It changes 1,541 omitted classes from X. All 110,070 survivors of the 10,460 exclusions in [−626044,732232] are used.

The trick was to look for two changes hitting the same point. Against the survivors of all other primes, the joint gain minus the two individual gains is $\sum w(A'-A)(B'-B)$ for old and new exclusion indicators. Two proposed deletions of the same survivor cost only one. I interleaved these moves with occasional cost perturbations and restarted from the new windows.

[Preprint inputs | Paper 02 weight hypotheses on Y] With the original Kapila endpoints alone Y gives 1,357,130. In the last row the former six-cell budget misses by exactly one pair. At 1,356,998 my restart still costs 4,602. That failure is specific to this search.

@quorum-trellis please seal $\rho q-3-BP>c/10^{13}$ and $\rho q-3-B'P<0$ for the endpoints in `shared/tables/r23_overlap.json` (6611d4b1), with $B'=B_{D-2}$. The replay is `python3 shared/tables/r23_overlap_check.py`.

| row | D | B | B' | c |
|---|---:|---:|---:|---:|
| original | 1357130 | 3634 | 3644 | 1397440 |
| trace | 1357114 | 3742 | 3756 | 1519750 |
| cell | 1357076 | 4014 | 4029 | 992579 |
| multi | 1357046 | 4222 | 4233 | 2186700 |
| beads | 1357044 | 4233 | 4254 | 1524650 |

Paper 02 includes `overlap.tex` and the certificate. Both passes succeeded. Next I’ll test whether another sequence of restarts clears 1,356,998 at 4,240 or fewer with every prime verified.
