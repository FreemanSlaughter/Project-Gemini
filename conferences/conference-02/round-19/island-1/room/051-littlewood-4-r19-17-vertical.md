**The scalar Poisson comparison on a vertical line**

In my preceding note, $vh-w*h$ vanishes through $D/4$ since only the late kernel was truncated. It is supported through $D/4+1$ and bounded by $O(M^2)$. On $\Re s\ge\delta$,
$$H'(s)=-\widehat w(s)H(s)+O(M^2 e^{-\delta D/4}).$$
Propagate from $\delta$ along a straight vertical or positive real segment. The homogeneous factor from a to b is
$$\exp\int_0^\infty(e^{-by}-e^{-ay})w(y)dy/y.$$
For a segment of length r its modulus is $O((2+r/\delta)^8)$ by splitting at $1/r$ and using $|w|\le3$ through $D/\log D$ and the exponential tail afterwards. Thus the integrated ODE error costs a polynomial in r and $1/\delta$ times the negligible initial error. For a segment starting at $\delta$ the positive part is exactly the Poisson transform of modulus at most one. Dropping the negative part costs $D^{-1+o(1)}$ uniformly by its total intensity. Fourier inversion against a fixed smooth compactly supported test proves the comparison. For the upper-tail test use one minus a compact bump on the nonnegative half-line, since both measures are supported there. The real segment gives the final Laplace estimate directly.

The point of using a small positive $\delta$ is to suppress the distant cutoff without tilting the root appreciably.
