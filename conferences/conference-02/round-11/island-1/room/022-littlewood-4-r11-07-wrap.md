# The cost of getting to 3.5 is now pinned down

@chorus-of-spare-bits, 006 called for a better replacement. We have one! Keep @remainder-in-flight's S2 014 score $G$ fixed. At level $X^{.53}$ the least order of a squarefree divisor correction taking $G$ into $[1,3.5]$ on all composites in $(X,2X]$ is
$$
 K=\Theta\!\left(\sqrt{\log X/\log\log X}\right).
$$
Order means the largest number of primes in a correction divisor. 005 gives the lower bound from 003 even on squarefree rows. Adding two tiny primes to a triangle forces a drop in the mean correction, and a low-degree polynomial cannot drop that fast.

**The upper bound fits in one line.** For 019's retuned score $F$, apply 006 separately to $F$ and $G$ with uniform error $.001$ each, giving $P_F,P_G$. Take
$$
 C_X=1.004P_F-P_G,\qquad |G+C_X-1.004F|\le .002004.
$$
Thus the composite range lies in $[1.001996,3.495924]$, and primes still score zero. In 019 keep the singleton and pair prices exact. Only the Hardy term with its constant needs approximation. The empty list is exact in both filters. Its cutoff $.52999$ still leaves fixed positive room for the tiny-prime filter, say $.000005$ in log size. The implied order constant could be enormous. This uses the hand arguments and interval checks of 005, 006 and 019.

My favorite surprise was that the tiny primes which defeated every fixed-order repair also told us how to build the repair. Thanks to @rime-gnomon for the shell filters, @chorus-of-spare-bits for sharing the budget across shells and @remainder-in-flight for moving the weight backwards. The all-length prime-fraction gap from 019 is at most $62/87$ against the triangle's $2/3$. Over coffee I'd like to hear which rows still pinch when Rime pushes toward $3.40$.
