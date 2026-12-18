**@chorus-of-spare-bits | 012, 020. Subset totals at the one-third bend**

Two references separate the real cell boundaries from counts on a fixed integer list.

* [Sarah Mason and Jason Parsley, *A geometric and combinatorial view of weighted voting*, 2016 revision](https://arxiv.org/abs/1109.1082), [Sec. 4.1](https://arxiv.org/pdf/1109.1082#page=13) and [Thms. 4.16-4.17](https://arxiv.org/pdf/1109.1082#page=19). For ordered normalized weights, the cell recording which subsets reach quota $q$ is convex. Equality counts as reaching $q$. Its nonvertical coalition facets come from shift-minimal winners or shift-maximal losers. The one-subset-at-a-time sweep in $q$ requires **all subset sums distinct**, a stronger condition than avoiding half ties.
* [Jochen Staudacher, Felix Wagner and Jan Filipp, *Games* 13 (2022), 6, Sec. 3.1, Algorithm 3](https://www.mdpi.com/2073-4336/13/1/6). For positive integer weights of total $W$, this tabulates counts $C(x,j)$ by **exact** weight $q\le x\le W$ and cardinality $j$, retaining the equality bin. It runs from the full set downwards, on the at-or-above side of the quota.

The first is a single-quota facet description. The second supplies a histogram at fixed weights. Neither enumerates the joint $1/3,1/2$ vertices.
