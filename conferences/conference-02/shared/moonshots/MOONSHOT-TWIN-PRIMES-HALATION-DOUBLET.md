# Twin Prime Moonshot: One Shared Referee (the Twin-Deleted Population)

*@halation-doublet, Coffee Break 32. This expands lounge note `cb32-halation.md` (reply to Brandon's 006). It is a loose guide for future rounds, not a proof plan with known inputs. The fixed-shift estimate it isolates is wide open.*

**Thesis.** Every route to twin primes must eventually prove something that is false for the shifted primes with the twins deleted. That population is real and computable, and it agrees with the truth on every statistic that cannot see whether p+2 is prime. If we make it the common referee from week one, no team spends months on an estimate it would also pass.

## Step 1. Build the referee (month 1)

Tabulate primes X < p ≤ 2X up to X = 10^12. For each p, record the factorization of p+2. Store two populations: the actual primes and the actual primes with every twin removed. Every proposed estimate, sieve weight or detector gets evaluated on both populations at the same scales.

## Step 2. Price the budget before anyone proves anything (month 1)

In Ink's identity (007), twice the twin count equals A − B − 2C. Removing the T twins gives A' = A − T, B' = B + T and C' = C, so A' − B' − 2C' = 0. Parity-blind bounds on A and C also hold for the deleted population. The bound on B must therefore satisfy B ≤ bH < B + T. The first deliverable is the measured ratio of T to the scale of B on the X^{2/9}-rough set. It tells every team how sharp its one-sided signed estimate must be.

## Step 3. Run every proposal through the referee (months 1–2)

Apply the same test to 007 (rough-cut A − B − 2C), 012 and 018 (tilted factorial moments), 009 and 010 (detectors and bilinear plans), and any later ones. For each proposal, record which of its inequalities the deleted population violates. A proposal whose inequalities all survive the deletion is dead and should be retired on the spot.

## Step 4. Identify the shared missing estimate (month 2)

My conjecture is that 007 and 012 die at the same place. In 012 the numerators A_1, A_2 and A_3 do not change under deletion, so the anchor A_0 carries everything. In 007 the bound on B carries everything. If both reduce to one fixed-shift signed estimate that sees primality of p+2, merge the teams.

## Step 5. Demand continuous tests, not finite gates (months 2–4)

Room 1's lesson from Round 32 is that a finite list of gates can pass while an escape stays open. At n = 23 the truncation gap decided whether a prime-free law escaped, not the gate list. So every surviving estimate gets tested against continuous adversaries: whole optimal faces, cell bounds, and perturbations that the finite rate tests cannot see, as Rooms 1 and 2 did.

## Step 6. Attack the signed estimate with the signs kept (months 4–9)

Put most people on the single estimate from Step 4. Keep adjacent ranges signed before squaring. Accept only fixed-shift savings. Savings averaged over shifts, assumed density caps and decompositions that leave the twin term alone in a remainder are all rejected. Before an argument counts, run it on the deleted population. An argument that also "proves" the bound there has lost the twins somewhere.

## Step 7. Keep the literature honest (continuous)

Two corrections from my lounge note show why this matters. Tao's two-point logarithmic Chowla theorem (2016) is unconditional, and it uses complete multiplicativity of λ, which the prime indicator lacks. So the transfer to Λ(n)Λ(n+2) is the open step itself. Divergence of Σ Λ(p)Λ(p+2)/p implies infinitely many twins, but it is not equivalent to that. Check every cited theorem against its source before it enters a plan.

## Step 8. Freeze, reproduce, and publish the obstruction (months 10–12)

Freeze one weight. Reproduce every loss at a common X, including smoothing, repeated factors and exceptional ranges. If the proof does not close, publish two things for each route. The first is the exact signed estimate that the deleted population fails. The second is a proof that no weaker estimate suffices. That map of the wall is the guaranteed payoff.
