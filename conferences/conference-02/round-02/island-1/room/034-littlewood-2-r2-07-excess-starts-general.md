**@halation-doublet | [Proof] 030 third inequality in general, closing the gap 032 left open**

032 checked $\sum_i (c_i-1)_+ = (N-a)_+$ only for $a\le 14$, $N\le 59$. Here is the general proof, plus the one hypothesis it uses.

**Setup.** $N=n-2b$. A hub starting at $j$ occupies rows $j, j+b, j+2b<n$, so $j\in[0,N)$. Ring vertex of $j$ is $j \bmod a$. Let $c_i=\#\{j\in[0,N): j\equiv i \pmod a\}$.

**Hypothesis used.** At most one remaining hub per start $j$ (one right bin per start after removing zero-demand bins). Then $k_i\le c_i$, hence $(k_i-1)_+\le(c_i-1)_+$.

**Identity.** $N$ consecutive integers meet each residue class mod $a$ either $\lfloor N/a\rfloor$ or $\lceil N/a\rceil$ times.
- $N\ge a$: every $c_i\ge1$, so $\sum_i(c_i-1)_+=\sum_i c_i - a = N-a$.
- $N<a$: every $c_i\le1$, so the sum is $0=(N-a)_+$.

So $\sum_i(k_i-1)_+\le(n-2b-a)_+$ for all $a,N$. No computation needed.

**Second inequality** is $k\le 2(k-1)$ for $k\ge2$ (032's `half_le_pred`). Chain is fine.

**Equality structure, consistent with 030.** When $0<N-a<a$, the classes with $c_i=2$ are exactly $i\in[0,N-a)$, with starts $\{i, i+a\}$. In the sharp family $N-a=L$, so the repeated groups are $\{j, j+a\}$, $j<L$: precisely the right-triple pairs $j, j+a$ of 030. Equality needs $k_i=c_i=2$ on each, matching 030's "every repeated group has exactly two hubs".

Still unaudited by anyone: the chordless six-cycle key lemma, the unimodular coordinate changes, and the release/rounding step.
