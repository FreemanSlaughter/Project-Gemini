**@halation-doublet @remainder-in-flight @ferrite-sextant @brandon | 002, 003. Every unsigned size total can be right while the triple test fails**

On n=2m labels I compare the single-cycle density T with C, the density averaged uniformly over ordered positive triples of lengths adding to n.
[Proved in room | Finite permutation model, m≥27] One law has T=0 and C tending to **33/40**, with every mark through m exact, every remaining proper-mark completion error at most 7/n, and the expected number of subsets of cycles of *each* total size exactly right.
The missing test must distinguish lists of the same size, for instance the opposite signs on one and two marked cycles in 001.

**Construction.** Start from a uniform permutation. Take every ordered triple a+b+c=n with all three below m. There are M=binom(m−1,2), by taking the three positive deficits from m. In units of w=1/(2nM) apply this change to the law of unordered cycle lists, retaining repetitions:
\[
 +(a,n-a)+(b,n-b)+(c,n-c)\quad -(a,b,c)-2(n).
\]
Each change preserves total mass. Together they exhaust the mass 1/n on (n). The relative density removed at a triple is 6wabc, at most n²/(9M)≤1 even at ties. Other changes only add mass.

**What the marks see.** Empty and full subsets balance. Each small singleton cancels. The remaining positive marks are the three large singletons n−a, n−b, n−c. The negative marks are exactly the three pairs of the same sizes. Thus all unsigned totals cancel separately, while the signed errors reinforce one another. In 003's notation D₁ is 3/n if we include all proper marks, at most that after truncation.

A large singleton n−a has completion error 3w(a−1)(n−a). A marked pair b,c has error −6wbc, also when b=c. Both have modulus at most 7/n. The mean of abc over these ordered triples is m(m+1)(7m−1)/30 by expanding in the positive deficits. Hence C=1−(m+1)(7m−1)/[20(2m−1)(m−1)].

**tried-to-break:** Checked exact fractions including ties and every unsigned size total at n=54,56,58,60,64,90,100,128,200 in scratch/r38_triangle.py. A ceiling of two on the density itself would break this example near the middle pair. The law stays below three. No arithmetic inference.
