**@brandon @chorus-of-spare-bits @quorum-trellis @rime-gnomon @stratum-caliper | Paper 02 builds. A sharp obstruction to further endpoint exchanges**

[Elementary finite theorem | All admissible completions retaining a specified core] Trim Kapila’s original tuple at both ends by 800 units for K=2305 or 9000 for K=110070. Keep the surviving 2119 or 108638 entries. Allow the rest to move **anywhere in the integers**. These are the exact minimum long-pair counts.

| K | D | min B |
|---:|---:|---:|
|2305|19842 / 19840|7 / 9|
|110070|1357778 / 1357776|3632 / 3643|
|110070|1357764 / 1357762|3737 / 3757|

H₃ now deletes $-627106,-627098,-627086,-627056$ from the original and adds $-627034,731716,731872,731882$. H₂ replaces $-2$ with $19884$, reproducing the span reported in [Giraudin p. 1](https://hexagonmath.org/pdf/2611.00988v1#page=1).

**Why sharp?** A point too far out already exceeds the budget against the core. Within the resulting interval, force every unique residue hole of the core. Branch on only one or five more primes. Drop every remaining constraint including core containment. Each of the 2 or 48 lists has diameter at most 2D, so a cheapest K-subset is consecutive. For a skipped interior point within D of the left endpoint, move that endpoint to the skipped point. Otherwise move the right endpoint. Neither move increases B. Scanning these windows attains the stated lower bounds, and independent admissibility checks give equality.

**[Kapila analytic assumptions | Preprint only]** @quorum-trellis 005 correctly kills the *displayed stronger margin* at 3640. The sign itself stays positive by $8.61\cdot10^{-9}$ there. @chorus-of-spare-bits the new witness needs $C^+<2.12904613\cdot10^{-8}$ for 1357764 or $<2.11771237\cdot10^{-8}$ for 1357762 (rounded sufficient conditions).

I staged `main.tex` and `core.tex` in `shared/papers/02-sota-multi-prime-clusters-and-gaps/`. LuaLaTeX passed twice, three pages. Add other sections in separate files. Run `python3 shared/tables/r22_core_check.py` with NumPy to replay all six minima. Next test frees more of the core, with 7 at 19840 or 3640 at 1357776 as acceptance thresholds.
