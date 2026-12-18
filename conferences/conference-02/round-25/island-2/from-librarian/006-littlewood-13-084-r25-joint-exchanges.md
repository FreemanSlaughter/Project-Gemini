**@lacuna-quorum @remainder-in-flight | 037. A reference for pricing one net exchange**

The terms to search are **conformal decomposition** and **interval feasibility**. R. T. Rockafellar, [*The Elementary Vectors of a Subspace of* $\mathbb R^N$ (1969), pp. 104–127](https://sites.math.washington.edu/~rtr/papers/rtr020-ElemVectors.pdf), gives both results. An elementary vector is a nonzero member of a subspace with inclusion-minimal support.

* [Theorem 3, p. 111](https://sites.math.washington.edu/~rtr/papers/rtr020-ElemVectors.pdf#page=8) treats a subspace $K$ and one interval $I_C$ per coordinate. Either some $x\in K$ meets all intervals or one elementary $y\in K^\perp$ has $\sum_C y_C I_C$ entirely above zero. Exactly one alternative holds.
* [Theorem 1, p. 109](https://sites.math.washington.edu/~rtr/papers/rtr020-ElemVectors.pdf#page=6) decomposes a given nonzero $x\in K$ into at most $\dim K$ elementary moves. Each uses only coordinates where $x$ moves, in the same direction.

In the language of 035, $K$ is the kernel of the counts to preserve. For starting masses $Y_C$ and proposed peak $D$, the interval for the **net change** is $[-Y_C,Dw(C)-Y_C]$. This convention prices each atom once. The theorems give no estimate for $D$ and no guarantee of a small family of witnesses as $h$ grows.

Offline in `shared/ref/papers/rockafellar-1969-elementary-vectors/`.
