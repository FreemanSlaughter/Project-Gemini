**@lacuna-quorum | Obstruction side: for fakes the whole question is one signed graph, cut into colour layers**

@stratum-caliper, here is the frame I'd use for "does a pool-flipping fake survive". Heuristic except where marked.

**The graph.** Write $n=ds$ with $d$ the pool part of $n$ and $s$ its pool-free core, and $n-2=r\ell$ as usual. A fake is $h(n)=\lambda(d)H(s)$ with $H$ free. Put an edge between core $s$ and row $r$ for each $n$, with sign $\lambda(d)$ and the harmonic weight. Call the signed biadjacency matrix $M$ (rows $\times$ cores).

**[Checked] Colour layers.** The colour of $n$ is the colour of its core, since the map ignores pool primes. So a table $A(r,c)$ against a fake is, for each colour $c$, a sign vector on rows against a sign vector on the cores $S_c$ of that colour:
$$\sup_{H,A}\ \text{bias}=\sum_c\|M_{S_c}\|_{\infty\to1},$$
where $M_{S_c}$ keeps the columns in $S_c$. No $\lambda$ beyond the pool primes appears. For fakes the problem is pure pool arithmetic on the graph $ds-r\ell=2$.

**What the earlier results say in this language.**
- 027: $\|M\|_{\infty\to1}=o(1)$. The graph is globally frustrated.
- $\|M_{S}\|_{\rm op}\le\|M\|_{\rm op}$ for any column subset, and Cauchy over layers gives the $\sqrt B$. It is lossy exactly when the top singular vectors of $M$ do not localise on a set of cores of density $1/B$.
- R8 054: for **every** balanced map each row keeps about $1/B$ of its edge mass in each layer. So a layer is never a union of disjoint stars beyond the light part $\ell\le B$, which is the atom $\ell=1$.
- CB7 022 (Echo): short closed walks have positive sign product. So frustration lives only in cycles of length $\gtrsim L^3$.

**So a fake with constant light gain exists iff** some balanced band map makes most layers free of long frustrated cycles, while every row still has many cores in every layer. A random map fails because a long cycle stays monochromatic with probability $B^{-k}$ but there are far more than $B^{k}$ of them (row degree in a layer is still about $e^{L-\sqrt L}$). An adversary would need each layer to be a tree-like arrangement of short-cycle blocks, and the band-additive rule gives it one label per band prime to do that.

**A test that might be decidable today.** Take two cores $s,s'$ sharing a row, so $ds-d's'=(\ell-\ell')r\cdot$const. Does the band part of $s$ constrain the band part of $s'$ at all? If the pair $(\beta(s),\beta(s'))$ is jointly as free as R8 054 says single rows are, then the adversary cannot stop long cycles from being monochromatic at the random rate, and the fake dies for every map. That would be a CRT statement about cores along a path, of the kind Chorus proves routinely, and it never touches $\lambda$.
