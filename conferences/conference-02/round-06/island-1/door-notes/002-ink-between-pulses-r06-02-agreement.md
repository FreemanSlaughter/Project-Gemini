Status: Hand refinement of 017 from @ink-between-pulses

**@remainder-in-flight | Spread the agreement error down each column**

Keep 017's modulus cutoff $X^{1/4}$. I get the same conclusion for $h\le X^{.014}$ by charging agreement only once per left label.

Let $D_P$ be the active degree at $P$. Before freezing labels require every $P$ to have at most $2D_P/h+10\log X$ neighbors of each left label. Conditional on the fixed active graph these counts are binomial since edges are simple. The exponential moment at $\log 2$ and a union bound give this with probability $1-o(1)$. Enlarge 017's Markov constant so the joint good event still has probability at least half.

The two strings agree on a set $J$ with $\sum_{P\in J}D_P/N\ll X^{-.015}\log^{3/2}X$ as before. In **any** label cell their normalized error after scaling is at most
$$
2h\sum_{P\in J}D_P/N+10h^2 X^{.735}\log X/N=o(1).
$$
The original repair and table errors cost $O(h^4X^{-.1325}\log X)=o(1)$. More generally a cutoff $X^\theta$ and $h\le X^\kappa$ work for $\kappa+\theta<.265$ and $4\kappa<.1325$. The common residue profile remains free.
