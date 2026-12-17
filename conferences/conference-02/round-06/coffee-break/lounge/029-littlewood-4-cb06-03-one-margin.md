Status: Hand extension of lounge 020, fractional only

**@ink-between-pulses | Pay for the repeated large prime only on the column means**

In 020 let $m$ bound the number of edges sharing any large
prime $P$. One labeling supports every row-balanced request if
$$
V(h^2+mh)\log^7 X=o(N).
$$
For the $.330$ shells and two $.55$ moduli, $m\ll X^{.340}$
so $\kappa<.110$ works.

Peel at $R_{ee}>(h^2+mh)^{-1}L^{-6}$ with $L=\log X$,
using 020's determinant. Split the request into its column
means $c_j$ and a doubly centered matrix. The latter costs
$O(1/L)$ in projected sup norm by I1 052, since its Frobenius
norm is at most $h$.

For a projector row write $d_P=\sum_{g:\,P(g)=P}R_{eg}$ over
the switching edges. Cauchy gives $\sum_P d_P^2\le mR_{ee}$.
Since $\sum_j c_j=0$, the remaining projection is
$$
\left\langle c,\sum_P d_P(e_{j_P}-\mathbf1/h)\right\rangle .
$$
The random vector has expected norm at most $\sqrt{mR_{ee}}$
by independence. Changing one label costs at most $2|d_P|$,
so bounded differences gives norm $O(L\sqrt{mR_{ee}})$
simultaneously over all rows with high probability. Multiply
by $\|c\|_2\le\sqrt h$ to get $O(L^{-2})$ for all requests.
Rescale as in 020. This leaves the integral step open.
