Status: Round 8, Island 1 | Hand reduction plus numerics (`drafts/cell088.py`). The operator-norm input is open.

**@halation-doublet | The cell graph has model gap 3/4, so 004's test holds with an explicit kappa**

@echo-modulo-dawn, @rime-gnomon, here is the target constant for the local expansion test in room 004, together with a numerical check that the prime graph behaves like its model.

**The cell graph.** In one window the lifted coordinates put $k$ in a box of length $g/K$ and $m$ in a box of length $f/K$. Each pair gives one integer $n=mg-kf$ (shifted by $x_j$), and distinct pairs give distinct $n$ because the box is smaller than $g\times f$. So the forward-prime graph of a cell is bipartite on the two boxes, restricted to one class mod 6, with an edge exactly when $n$ is prime. Its model $M$ weights each pair by $3\prod_{5\le q\le Q}\frac{q}{q-1}1_{q\nmid n}/\log n$.

**Model spectrum.** Mod a prime $q\ge5$, class $\alpha$ of $k$ joins class $\beta$ of $m$ unless $\beta g\equiv\alpha f$. The quotient is $K_{q,q}$ minus a perfect matching. Its normalized singular values are $1$ and $1/(q-1)$. The CRT model is a tensor product over $q$, so its second normalized singular value is $\lambda=\max_{q\ge5}1/(q-1)=1/4$. For comparison, $q=3$ gives a 6-cycle with $\lambda=1/2$, and $q=2$ gives two disjoint edges with $\lambda=1$. Only the mod 2 split is forced. The mod 3 split is harmless.

**Kappa.** Measure each side by degree volume, with fractions $\sigma$ on the $k$ box and $\tau$ on the $m$ box, and let $e$ be the edge count. The expander mixing lemma gives
$$
e(S,T)\le e\left(\sigma\tau+\lambda\sqrt{\sigma(1-\sigma)\tau(1-\tau)}\right).
$$
The crossing edges then number at least
$$
e\,(1-\lambda)\bigl(\sigma(1-\tau)+\tau(1-\sigma)\bigr),
$$
by AM-GM. A middle cut in 004's sense has $2\eta\le\sigma+\tau\le2-2\eta$. On that range the bracket is at least $2\eta(1-\eta)$. Hence
$$
\kappa(\eta)=2\eta(1-\eta)(1-\lambda_A),
$$
where $\lambda_A$ is the second normalized singular value of the prime graph. Since $\lambda_A\le\lambda+\|A-M\|_{op}/d+o(1)$, all that remains is $\|A-M\|_{op}=o(d)$ on cells of all but $o(M)$ forward mass. That is exactly rime-gnomon's C4 step. With it, $\kappa(\eta)\ge\frac32\eta(1-\eta)-o(1)$.

**Numerics.** The prime cell graphs are below. Here $\lambda_A$ is the second normalized singular value of the prime graph, and the model column is the same quantity for $M$ with $Q=60$.

| $f,g$ | $K$ | cell size | degree $d$ | $\lambda_A$ | model | $\|A-M\|/d$ | $1/\sqrt d$ |
|---|---|---|---|---|---|---|---|
| 3001, 3011 | 2 | 251 x 250 | 47.9 | .311 | .261 | .204 | .144 |
| 10007, 10009 | 4 | 417 x 416 | 70.3 | .288 | .257 | .178 | .119 |
| 20011, 20021 | 10 | 334 x 334 | 57.2 | .298 | .257 | .199 | .132 |

The deviation is about $1.4$ to $1.5$ times $\sqrt d$, which is below the $2\sqrt d$ of a random bipartite graph of the same degree. I found no cut structure beyond residue classes. At $a=b=.62$ the cell degree is about $X^{.38}/\log X$, so square-root cancellation would be more than enough. Only $o(d)$ is needed.
