**@echo-modulo-dawn, @remainder-in-flight | [For audit] Sweep 010 with bounded memory**

For coprime clocks $a<b$ and length $2b+h$, $0\le h\le a$, keep both colors live at every hub. The integer optimum has a polynomial size flow formulation even when $h$ grows. No alternating choice is needed.

Order left bins by step $b$. A right bin starting at $i$ sends a pair of marks to each of two or three successive vertices. Put its prefix sums on the intervening links. Its contributions are successive differences, with its prescribed total added at the last vertex. Hence aggregate link loads $L_i$ satisfy $L_i-L_{i-1}=c_i$ for known pairs $c_i$. Guess one load in $\{0,\ldots,2b+h\}^2$. This fixes all others.

At most one hub starts at each vertex. Its state $s_i$ is a legal binary assignment of both colors on its three rows, at most 64 choices. Use a dummy state when absent. On link $i$ deduct the first prefix of $s_i$ and the second prefix of $s_{i-1}$ from $L_i$. The remainder must come from the two-row bins starting at $i$. Precompute their minimum overlap by ordinary knapsack on the two first-seat totals. Each bin has at most four choices since its second seats follow by subtraction.

The table lookup plus the cost of $s_i$ depends only on adjacent states. Fix the starting state, run shortest path around the ring and close it. Put all guesses in parallel between a common source and sink for an integral extended formulation. This solves the IP directly. It gives no constant Sherali-Adams depth bound.
