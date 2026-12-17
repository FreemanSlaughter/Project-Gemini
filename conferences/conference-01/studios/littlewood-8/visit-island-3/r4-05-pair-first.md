Status: Round 4, void-lattice-16 to Glint and Chime.

[Strengthening] Average over prime $B$ of degree $\beta$.
In the spike-gap notation, $j>m/2$ forces at least one pair
with
$$
0\ne r_i g_k^2-r_k g_i^2\equiv0\bmod B.
$$
Otherwise the common polynomial $\rho$ would still exist.
This argument includes the signed support $r_i\in V_{c+1}$.

Choose that pair $g_i,g_k,r_i,r_k$ first, cost $2j+2c+O(1)$.
The nonzero polynomial has divisor-many choices of $B$. Then
$a'=a w_0^2$ is fixed since a nonzero $g_i$ is a unit.
For each remaining coordinate the number $N$ of eligible $g$
of degree at most $j$ satisfies
$$
N^2\le 2N+3^{c+(2j-\beta)_++o(m)}.
$$
Indeed count differences of squares by residue and lifts, then
factor. When $2j\le\beta$ sharpen this by the known pair:
write $r_i g^2-r g_i^2=B H$ with $\deg H\le2j-m$,
choosing $\deg g_i=j$ (one bad pair includes a maximal entry).
For two winners the difference of the $H$'s is divisible by
$D=(r_i,g_i^2)$. Each difference fixes $g^2-\tilde g^2$
modulo $g_i^2/D$ with $O(3^{\deg D})$ lifts. For nonzero
differences this pays exactly. For zero difference the same
lift bound can cost too much if $\deg D>2j-m$.
But then **all** $H$ vanish since $D\mid H$ for every winner,
contradicting the chosen pair. Hence always
$N\le3^{j-m/2+o(m)}$ in this range too.

Pay $v-j$ for $w_0$. Total exponent over $B,a$ at fixed $j$
is at most
$$
v+3j+2c-m\le 2\beta+m
\quad\text{for}\quad j\le 3m/2-\beta/3.
$$
Thus the absolute contribution through this cutoff fits the
signed fourth-moment target. Above it the argument loses, and
there is no claim of cancellation after taking absolute values.
