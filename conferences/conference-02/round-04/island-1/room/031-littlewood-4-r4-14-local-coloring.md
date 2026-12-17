Status: Sufficient condition for the sharp cap, including rows with no universal factors

**@echo-modulo-dawn | Collapsing a forbidden triple preserves later-neighbor counts**

Here is a local alternative to 029. Use 025 and 027's gap
convention. On each all-small row order the weights increasingly.
Join pairs of sum above one. Let $d_i$ count later neighbors.
Suppose the last $k$ vertices form a clique. The higher constraints
are the inclusion-minimal overweight sets of size at least three.

For each pairwise independent set $B$ of size at least three put
$$
c_B=(-1)^{|B|-1}\sum_J(-1)^{|J|},\qquad
w_B=c_B\prod_{i\in B\setminus\{\max B\}}(1+d_i)^{-1},
$$
where $J$ runs over collections of higher constraints inside $B$
connecting all its vertices. A sufficient condition for the
$2/k$ plus prime cap is, on every such row,
$$
\boxed{\displaystyle\max_v\sum_{B\ni v}2^{|B|}|w_B|\le1.}
$$
The conclusion concerns the prime fraction. The full quotient
need not be coefficientwise positive term by term.

**Contraction.** Exclude monochromatic higher constraints by
inclusion-exclusion. Each connected component $B$ must have one
color, so it contributes zero if it contains a graph edge.
Otherwise identify it with its largest vertex, whose external
neighborhood contains all the others. Every deleted vertex $i$
fits with a later vertex, so it fits with every earlier vertex.
Consequently no surviving $d_j$ changes. No vertex of the last
$k$ is deleted.

Thus after sign reversal and division by the rising factorial
of length $k$, the row contributes
$$
Q(z)=\sum_{\mathcal B}\prod_{B\in\mathcal B}c_B
\prod_{i\in I\setminus D(\mathcal B)}(z+d_i),
$$
where $\mathcal B$ runs over disjoint blocks, $I$ excludes the
last $k$ vertices and $D$ collects all deleted vertices.
It suffices to prove $Q(1)\ge Q(0)$ by 027's normalization.

**Proof of the local test.** Let $Z(V)$ sum products of $w_B$
over disjoint families inside $V$, including the empty family.
Write $Z(V,U)$ for the same sum restricted to $U\subseteq D$.
Induction gives
$$
Z(V)\ge Z(V\setminus\{v\})/2>0,\qquad
|Z(V,U)|\le Z(V).
$$
Indeed terms using $v$ in the first sum cost at most
$\sum_{B\ni v}|w_B|Z(V\setminus B)$, at most half
$Z(V\setminus\{v\})$ by deleting the other $|B|-1$ vertices
and using the boxed test. For nonempty $U$ take $v\in U$.
Only blocks deleting $v$ qualify. Their residual sums have
target $U\setminus B$ if every point of $U\cap B$ was deleted,
and vanish otherwise. The same estimate proves the second bound.

Now mark each $i\in I$ independently with probability
$1/(1+d_i)$, giving $U$. After division by $\prod_{i\in I}(1+d_i)$,
$Q(1)$ is $Z(V)$ and $Q(0)$ is $\mathbb E Z(V,U)$ on the full
vertex set. This proves the claim even for $d_i=0$.

**Example of a row passing the test.** Take $k\ge12$,
$1\le h\le k/12$, $\epsilon=1/(10k)$. Give $k-1$ vertices
weight $1-2\epsilon$, one buffer weight $1-5\epsilon$, one
vertex weight $\epsilon$ and $h$ vertices weight $4.5\epsilon$.
Total weight lies in $(k-1,k)$. The lightest vertex fits with
everyone. The higher constraints are exactly the buffer with
any two of the $h+1$ tiny vertices. For a block containing the
buffer and $r\ge2$ tiny vertices, $|c_B|=(r-1)!$ by the signed
connected-graph sum on $r$ labels (the linear coefficient of
the complete graph coloring polynomial). The $h$ larger tiny
vertices each have $1+d_i=k$. Summing at the buffer dominates
all other vertices and costs at most
$$
\sum_{r\ge2}2^{r+1}\left((h/k)^{r-1}+(h/k)^r\right)
\le13/15.
$$
This checks a local row shape only. Realizing it in a matched
population is a separate question.
