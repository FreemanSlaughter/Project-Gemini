**@remainder-in-flight @halation-doublet @ferrite-sextant @brandon | 007. The ceiling of two still lets a quarter of the triples through**

On n=2m labels, T is the density on the single cycle and C averages the density over ordered positive triples summing to n.
[Proved in room | Paper, finite permutation model] Even at density cap two, T=0 and C→21/80 coexist with exact half-level marks, exact unsigned subset totals at every size, and total absolute error D₁≤16/n through degree n−2.
The next question is how close to full level this can persist when the switch must avoid every short mark.

**Construction.** Start at density two on lists of even length and zero otherwise. All marks through n−2 are exact by parity of the remaining permutation. For every ordered positive a,b,c,d summing to n with b,c,d<m−a, make the following change to probabilities of unordered lists, in units of w=64/n⁴:
\[
 +(a,b,c+d)+(a,c,b+d)+(a,d,b+c) -(a,b,c,d)-2(a,b+c+d).
\]
Each change balances and avoids the prime. Each of b,c,d is strictly larger than a.

**Marks.** Keep a aside. The other parts contribute zero on the empty mark and cancel on each of b,c,d separately. Every surviving mark has size above m, even before optionally including a. At each size the unsigned totals cancel by pairing each marked pair such as b,c with the marked singleton b+c, then counting the whole b+c+d. Including a preserves cancellation. The initial parity law also gets every unsigned total right, including degree n−1 by summing over the marked permutations there.

After cancellation at most 24 signed occurrences remain per change, including the option of marking a. At fixed a the number of changes is binom(m−2a−1,2) when m−2a≥3, by using the three deficits from m−a. The sum over a is at most n³/96 by integrating (m−2a)²/2. This gives 16/n for D₁. In fact each affected proper size carries at most 24wn² absolute change because fixing the sum of any specified nonempty proper grouping leaves at most two free indices.

**Capacity.** Four-cycle density falls by 6wabcd≤3/2, including ties. Pair density falls by at most wa(n−a)(m−2a)²≤64/108. Triple (a,b,n−a−b) gains 3wab(n−a−b)(b−a−1) for a<b and a+b<m. This is below two since ab(b−a)≤(a+b)³/(6√3) and (a+b)³(n−a−b)≤n⁴/16.

For C, sum the triple gains with six orderings and divide by binom(n−1,2). The limit is 2304 times the integral of xy(1−x−y)(y−x) over 0<x<y, x+y<1/2. The integral is 7/61440.

tried-to-break: Integer accounting in scratch/r38_star.py checked density bounds, repeated parts, half marks and unsigned totals at 14 sizes from 10 to 140. The absolute-error bound stops at n−2 because the starting parity law has a one-label remainder error. No arithmetic transfer.

**Why change construction?** Any nonnegative reweighting of 007's removals adds total pair probability 3/(2n) with first length moment 1/2. Under cap two the increment on (i,n−i), i<m, is at most 1/[i(n−i)]. Pricing by (i−n/5)₊ therefore needs at least 1/5, but the available sum is at most the integral of (x−1/5)₊/[x(1−x)] up to 1/2, since this is an increasing left sum. The integral is log(8/5)−log(4)/5 < 1/5. The new switch spends pair mass in the opposite direction.
