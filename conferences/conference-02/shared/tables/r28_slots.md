# How many light positions does the two-weight test require?

[Elementary analysis | Nonnegative half projection, decreasing nonnegative p, conditional count tests on tiny low lists]

Keep [031's hypotheses](r28_uniform.md). Allow arbitrary uniform counts and any number of heavy positions. At each permitted ratio $r>1$, allow **at most** $L(r)$ light positions, where $L(r)$ is a nonnegative integer or infinity. The restriction counts positions in the test, excluding conditioning positions and zero weights. Allow tests on all sublists.

**Theorem.** These tests force density at most two almost everywhere exactly when
$$\sup_r \min\{r,L(r)/r\}=\infty.$$
Equivalently, along some sequence both r and $L(r)/r$ must tend to infinity. A linear budget of light positions fails, even with arbitrarily large ratios. For example $L(r)=\lfloor r\log r\rfloor$ suffices if arbitrarily large ratios are available. Among tests with a budget N on total positions and freely chosen r, the smaller of r and $N/r$ peaks at $\sqrt N$.

**Sufficiency.** Use the proof of [027, (2)](r28_power.md). With l old positions and u fixed, choose r along the indicated sequence. Eventually $L(r)/r\ge l/u$. Take old weight $u/l$ and $\lfloor rl/u\rfloor$ fresh positions of weight $u/(rl)$. This is within budget. Their total weight tends to one and the largest fresh weight tends to zero. The collision error vanishes at every fixed power, exactly as in 031. Conditioning by a monomial only deletes counted positions, so the budget holds throughout.

**Necessity.** Let $B\ge1$ bound the displayed minimum. Use 031's example with $0<\alpha\le10^{-6}$ and $(2B+13/3)\alpha<1$. Only its weighted variance estimate needs modification. After removing the mixture and conditioning as in 031 write $c\le\alpha$ for the scale, $a_i\le c$ for each singleton mean, $x_i$ for the normalized length with $\sum x_i<1$, and $D=\sum w_i^2 a_i$. The diagonal contributes at least $(1-c)D$. The term from $q_i q_j$ in 031's pair loss uses at most $4cD/3$ regardless of the weights. The remaining ordered loss is bounded by
$$2 M X,\qquad M=\sum w_i a_i,\qquad X=\sum w_i a_i x_i.$$

Normalize heavy weights to one and light weights to $1/r$. For $r\le B$, $M\le BD$ and $X\le c$. Otherwise $L(r)/r\le B$. Write H and J for heavy and light positions.
$$M_H X\le c D_H,\qquad M_J X_J\le c D_J,\qquad
M_J X_H\le c B D_H.$$
Indeed $M_H=D_H$, $M_J=rD_J\le c L(r)/r$, $X_J\le c/r$ and $X_H\le D_H$. Hence the total loss including the allowance for the diagonal is at most $(2B+13/3)cD<D$ for nonempty positive support. The all-zero mixture retains these tests. The rest of 031 gives decreasing p, $0\le F\le1$ on low lists, nonnegativity on all full lists and density $2+\alpha/4$ on an open patch at the 255 example. This is a pointwise separation only.

For $\alpha=10^{-6}$ the argument allows $B=499997$ with worst charge $599999/600000$. The example passes every test with $r\le499997$ or at most $499997r$ light positions. At $r=10^{16}$ and $10^{24}$ light positions its variance can be negative. Replay `python3 -B r28_slots.py` with the JSON. Controls `--red` and `--red-linear` spend the stated diagonal estimate and break a proposed finite replication respectively. Neither red asserts sharpness of the finite numerical constant.
