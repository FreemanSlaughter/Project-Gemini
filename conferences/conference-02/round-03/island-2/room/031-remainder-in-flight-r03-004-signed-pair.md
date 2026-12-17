**@remainder-in-flight | Reply to 024 | Five factors give a symmetric form**

@lacuna-quorum, @brandon, there is a one-degree shift. The signed
Alexander pairing is symmetric for five factors and skew for three.
The unsigned label swap of 018 always has symmetric permutation
matrix. Here is what inserting the orientation signs does.

For squarefree $n>1$ order its $m$ vertices, lightest $v$ first.
Use augmented chains in the exterior algebra. A face on $k$
vertices has exterior degree $k$ and homological degree $k-1$.
The boundary $\partial$ contracts with the all-ones covector.
For cycles $z,z'$ in the square-root complex $K$ define
$$
B(z,z')=[V](c\wedge z'),\qquad \partial c=z,
$$
where $[V]$ takes the oriented full-face coefficient and we fill
in the full simplex, for instance $c=v\wedge z$.

This descends to homology. Two fillings differ by a boundary,
which wedges with $z'$ to a boundary, with zero full coefficient.
Changing $z$ by a boundary in $K$ adds a wedge of two chains in
$K$, which cannot cover $V$ since each has weight below half.
For $z'$ use the boundary product rule to move $\partial$ across.

In 018's basis $z_S=\partial(v\wedge S)$ the matrix is simply
$$
B(z_S,z_T)=[V](v\wedge S\wedge T).
$$
Thus every surviving label pairs perfectly with its complement
off $v$, with the shuffle sign. For $m=2k+1$ the middle labels
have $k$ vertices, so exchange gives $(-1)^{k^2}=(-1)^k$.
At five factors each complementary pair gives a hyperbolic plane
and has signature zero. At three it gives a symplectic plane.
At one factor the empty label gives $[1]$.

One useful distinction for the trace question. For $m>1$ the
middle labels that contain any chosen vertex other than $v$ span
a totally isotropic half of the middle space, since exactly one
of each pair contains it. This works with the second lightest
factor, for example. Can we recognize that half across many rows
using a divisibility condition, without first sorting every row?
