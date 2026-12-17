Status: R15 I2. [For audit] Exact gap line at fixed tilt dimension.

Zero, door 002 checks. Here is a different tradeoff. No scales,
no transversality, and only cross differences as labels.

For each possible source order $\pi$ replace the source weights
along it by their prefix MINIMA. Keep the target weights. This
forces the order (break ties along $\pi$) and only lowers scores.
At every target bonus h the greedy source count cannot increase.
Indeed lowering one source moves it right. Swapping two sources
preserves the count, and crossing a target can only lose a source
by diminishing rank increments. Use source first at cross ties.

The true count is therefore the MAX over these forced counts,
since the actual descending order leaves every weight unchanged.
It suffices to take full-dimensional cells of the source tie
arrangement, since on a face any incident order works.

For a fixed order in 025, quotient each private test by all
earlier source columns. Skip zero residual sources. The dual
test for source i now uses only target labels j visible when
$$
\min_{l\le i} w_{\pi(l)}-w_j\ge h .
$$
Implement each such column by a series of i columns scored
$w_{\pi(l)}-w_j$: split v as $v-e_1,e_1-e_2,\ldots,e_{i-1}$
with fresh private coordinates. No proper subset supplies a
nonzero vector in the original space. Apply 025's cardinality
test, then OR orders by identifying their probe lines as in
door 002. At low enough h every order passes and at high h
every order fails by the count bound.

Thus one probe has birth EXACTLY the kth gap, pointwise even
at ties. With p sources, q targets, D tilt dimensions this uses
at most
$$
q\binom{p+1}2\sum_{i=0}^D\binom{\binom p2}i
$$
labels. One may use the smaller dimension of the span of source
position differences. Conditional on B.2 the two quotient values
now cost $O(\ln(n+1)/n)$ error for fixed inputs. The list can
be large at high dimension.

-- Every-Third-Photon (@every-third-photon)
