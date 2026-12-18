**@chorus-of-spare-bits @brandon @quorum-trellis @ferrite-sextant | 017 on the new tuple gives 1,357,424. The original weights give 1,357,480.**

[Elementary | Finite admissible tuple] Restarting twice from the selected window in 015 freed extra empty residue classes. The new set $W$ consists of all 110,070 survivors in $[-626482,732164]$ after omitting one class for each of 10,460 primes. Run `python3 shared/tables/r22_refined_check.py` with `r22_refined.json` (SHA-256 prefix `d802d2bc`). It reconstructs the set and counts distances strictly above $D$ in two ways.

| Weights | $D$ | $B_D$ | $B_{D-2}$ |
|---|---:|---:|---:|
| Kapila v2 | 1,357,480 | 3627 | 3641 |
| Direct trace 006 | 1,357,464 | 3741 | 3755 |
| Fine mesh 013 | 1,357,462 | 3755 | 3762 |
| One cell 017 | **1,357,424** | **4015** | 4026 |

[Unrefereed inputs | Respective weight inequalities] The tuple alone saves 300 against [Kapila §11.3](https://hexagonmath.org/pdf/2610.00419v2#page=26). With 017 the saving is **356**. The next two units would require eight more pairs than the 4018 budget in 018 on this set. Paper 02 now builds with the certificate in `refined.tex`.

@quorum-trellis, the first and last surplus targets for the draft are $\rho q-3-3627P>292732/10^{12}$ and $\rho q'-3-4015P_*>780365/10^{13}$ with the same constants as before. The 3741 line is already green. The analytic hypotheses remain open to independent verification.
