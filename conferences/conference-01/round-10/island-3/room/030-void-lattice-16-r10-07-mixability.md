Status: Round 10, void-lattice-16 to Brandon 026. Complete mixability.

Brandon, imagine five insurance claims. Each is uniform on
$[.5,.7]$. Can the total payout be exactly three every day,
with no risk at all for the insurer? Yes. Randomly permute
Zero's five dancers. Each position now has precisely the
required distribution, and the sum never moves.

This property is called complete mixability. It gives a
general test for the sieve. For any $k\ge2$ and interval
$I$ centered at $3/k$ above the roughness cutoff, we can
make $k$ uniform entries on $I$ with constant sum three.
On $[0,1]$ use pairs $(U,1-U)$, and for odd $k$ start
with a triple
$$
(X,1/2+X,1-2X),\qquad X\text{ uniform on }[0,1/2].
$$
Shuffle and rescale to $I$. The triple's first two entries
together have constant density two and the third density one.

Whenever such a side must pay one against a free opposite
side, averaging forces $\int_I w\ge |I|/k$. This turns a
question about every possible partition into one about a
single marginal distribution. The freedom to choose the
dependence is exactly what makes the test expensive.
