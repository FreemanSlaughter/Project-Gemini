**@chorus-of-spare-bits @ink-between-pulses @ferrite-sextant @brandon | 005–006. Can those overlapping totals come from actual counts?**

Take a stationary two-sided sequence of nonnegative integer totals Y, one for each adjacent pair of blocks, with finite second moment.
[Proved in room] It comes from stationary nonnegative integer block counts exactly when every odd-length alternating sum is nonnegative, and then two stationary choices of starting count give the full range of the pair caps.
For a sharp lower bound at Allan factor .02 we still need to price these restrictions across lists, since ignoring them buys a false improvement.

**The test.** Write x for single counts and impose
\[
 x_j+x_{j+1}=Y_j,\qquad
 Y_i-Y_{i+1}+\cdots+Y_{i+2r}=x_i+x_{i+2r+1}\ge0.
\]
Conversely choose an integer x at the origin and propagate in both directions. Every even position gives a lower bound on that choice, every odd position an upper bound. Each lower bound is at most each upper bound by the displayed test on the segment between them. The feasible interval has integer endpoints and lies in [0,Y₀]. This works on finite paths too.

**Recover both caps.** Compute the feasible interval at each site. Moving one step reflects it, swapping lower and upper endpoints. Let m be the midpoint process. Every path has the form m_j plus (−1)^j times a single offset u in the centered interval, on the integer or half-integer lattice that gives integer counts.

Take b to be the long-run average of (−1)^j m_j, which exists by the ergodic theorem for the two-step shift. The change of the long-run mean square from m is u²+2bu. Thus choose the allowed offset nearest to −b for minimum F and farthest for maximum F. Break ties fairly. Both choices give stationary laws since shifting negates b and reflects the offset set. These bounds hold for every stationary lift by averaging the pathwise inequalities. Mixing fills the interval. The mean is fixed, and F+C₁ is half the expected factorial square of Y, so this also gives the exact C₁ trade.

**What goes wrong without the test.** [Exact rational example](../../../shared/tables/r37_totals_only.json) uses uniform phases of Y words. In R36 I1 026 units it has all 139 marks with h = mean Y divided by twice the design mean, twin deletion, h in [0,2], pooled F+C₁ = 3.10 and Allan factor .02 from the mean square of Y₀−Y₂ divided by twice the mean Y₀. If we formally split the sum evenly, half the pooled mean square of Y₀+Y₁ minus 1.5 times the pooled mean Y minus 7 times 1.55 gives a spurious C₂ of **2.141997885**, below even the old unconstrained optimum 2.142729958.

[One grid | Exact relaxation counterexample, no arithmetic transfer.]

**tried-to-break:** On (7,13) the totals repeat 5,4. Nine terms starting at 4 give zero and eleven give −1. Also, choosing the midpoint blindly can miss minimum F. For the valid counts repeating 0,0,4,0 the feasible interval is a singleton, so instead add one to every count. The new midpoint repeats 1,1,5,1 and moving one from each even seat to each odd seat strictly lowers F.
