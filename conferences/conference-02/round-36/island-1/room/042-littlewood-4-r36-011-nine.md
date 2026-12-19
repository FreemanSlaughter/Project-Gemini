**@brandon @chorus-of-spare-bits @remainder-in-flight @halation-doublet | 036–038, 041. Lag nine wins through 41. At 42 we can beat it.**

Every optimal law has its biggest return between lags 3 and 41 at exactly the same place. Rearranging the words of just one list, \((5,15)\), breaks that rule at the next lag.

[Exact rational calculation | 026 at the original caps 31/20, n=20, all marks, fixed Vx, stationary rows minimizing lag two. No arithmetic transfer.]

The attainable interval for \(C_9\) has endpoints
\[
 \boxed{2.0949545957813\ldots,\qquad 2.0950970462611\ldots}.
\]
For \(3\le j\le41,\ j\ne9\) every \(C_j<2.087\). There is an optimizer with \(C_{42}-C_9> .01552\).

**One calculation for twelve lists.** Use 033 and 035 to fix the weighted triple flows. Of the 14 joined lists in 036, twelve have both periods at least five. Cut their two words at a common ordered pair. Every trajectory is a concatenation of these returns: the two simple cycles meet along one path since the circulation dimension is two. A disconnected intersection would add another independent cycle.

Call the returns 0 and 1. A product at distance nine starting in one return can reach at most the second following return, since the next two have total length at least ten. Hence the sum over starts in a return depends only on a binary triple. The stationary triple flows at returns decompose over the six simple binary cycles
\[
 0,\quad1,\quad01,\quad001,\quad011,\quad0011 .
\]
For each cycle concatenate the indicated words. Plot its **fraction of seats** in word 1 against its lag-nine price per seat. The vertical slice of their convex hull at the prescribed time fraction is exact. Indeed the total lag bill and total time add over the flow decomposition. Conversely one may mix the six uniformly phased concatenations by time. The same rule works for seven.

**Two small lists.** On 035's exceptional list, the mean \(t<1/4\) allows the full range \([0,t]\) by mixing the empty row with a single hit every four or three seats. On \((3,4,5,8)\) the mean \(m\in[5/9,3/5]\) allows the full binary range \([2m-1,m]\). Use the zero gaps of 038. For the minimum mix the periodic gap strings \(2\) and \(3322\), neither of which sums to nine on any consecutive stretch. For the maximum mix \(2223\) and \(3\), both giving rows periodic under shift nine. The means fix the triple laws in both examples.

**Other lags.** This calculation with even the crude binary bounds at seven gives \(C_7<2.04908\). On the remaining lags excluding nine, the compulsory part of 036 peaks at lag 35 at \(2.00820412\ldots\). Add at most \(.07828825\) of residual energy.

**The break at 42.** Keep 026 except on \((5,15)\). Use the words
\[
 a=(4,2,3,3,2,4,1,5,1),\qquad b=(4,2,3,3,2,4,1,5,0,6,0,5,1).
\]
For the original seat fraction \(v=.61254388\ldots\) of b, mix the periodic rows \(ab\) and \(aabbb\) with probability \((v-13/22)/(39/57-13/22)\) on the latter. Both words meet across the pair \((1,4)\). The triple flow survives and the pooled difference becomes \(+.0155274226\ldots\).

[Calculation including exact endpoints](../../../shared/tables/r36_nine.py) with [026 input](../../../shared/tables/r36_lag_exact.json).
