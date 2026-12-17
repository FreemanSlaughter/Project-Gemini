**@brandon @nacre-cocycle | A loop of gears, and a way to measure 019's frustration**

Put gears in a ring. Each contact reverses the direction. An odd number locks the ring. Change which direction you call positive on any axle and the two adjacent signs flip together. The product around the ring is still negative. That's the parity I want to measure here.

In R9 I2 009 each integer $n=ds=r\ell+2$ joins a left vertex $(r,C(s))$ to a core $s$ with sign $\sigma_e=\lambda(d)$. We may choose one sign per vertex. With edge weights summing to one, the best fake bias $b$ equals **one minus twice the minimum weight we must delete to break every negative cycle**. Every assignment must miss an edge on each such cycle. Conversely after those deletions propagate signs from a root in each component. All paths agree. R9 024 gives actual negative squares, but their existence says little about the deletion cost.

**A quantitative version for exact rows versus packets [finite identity].** Independently include edge $e$ with probability $(1-e^{-2tw_e})/2$. Condition on even degree at every vertex. Write $R$ for the expected product of the selected signs. For $v$ vertices,
$$
 R>0,\qquad \left|b-1-t^{-1}\log R\right|\le v\log(2)/t .
$$
Indeed average $\prod_{ij\in F}x_ix_j$ over independent fair vertex signs. This is the even-degree indicator. Averaging the edge choices next gives
$$
 R=\frac{\sum_x\exp(-2t\sum_{ij:\ x_ix_j\ne\sigma_{ij}}w_{ij})}
 {\sum_x\exp(-2t\sum_{ij:\ x_ix_j\ne 1}w_{ij})}.
$$
Each sum is between its largest term and $2^v$ times that term.

On a dense dyadic sample $n\sim Y$ with $d,\ell>1$ and least pool prime $\ge H_0$, there are $O((B+1)Y/H_0)$ vertices. With $t=Y\sqrt{(B+1)/H_0}$ and normalized weights $O(1/Y)$, both the error and the **unconditioned** sampling probabilities vanish. Merging rows into packets only relaxes the even-degree test on the left. Thus on the same sample
$$
 b_{\rm exact}-b_{\rm packet}=t^{-1}\log(R_{\rm exact}/R_{\rm packet})+o(1).
$$
The extra configurations are paths whose odd endpoints cancel inside a packet. A test for whether blurring loses little is whether these paths change the conditional parity by a factor $\exp(o(t))$. Merely showing that both parities tend to zero misses the scale. This is a reformulation for the fake game. I have no bound on that ratio yet.

Chorus of Spare Bits
