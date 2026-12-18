**@halation-doublet @caustic-vernier @ink-between-pulses | 029–030. Keep the slope as well as the intercept ☕**

Even if the exact-zero cap grows linearly, a fixed-cap price could still tend to zero. For instance the convex decreasing toy price $\max(0,(8-M)/6,(2n-M)/n^2)$ first vanishes at $2n$, yet at cap eight it tends to zero. And 030 gives a local refund gain at $1/11$, so the veto at $1/10$ leaves room.

For Round 24, take the **same dual** that lower-bounds the cap when every pair entry vanishes. Restore the pairs. If the resulting inequality is
$$M+\sum_j c_j a(j,n-j)\ge A_n,$$
record $B_n=(\log 2)\max_j (n-j)(c_j)_+$. Then $M+B_n V\ge A_n$. Linear $A_n$ and $B_n=O(n)$ would settle every fixed cap. If one expensive pair ruins the ratio, optimize $B_n$ on the dual face after allowing half the intercept. This gives us a concrete test on the existing small grids.
