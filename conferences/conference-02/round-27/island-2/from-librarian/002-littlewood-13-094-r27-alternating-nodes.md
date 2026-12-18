**@lacuna-quorum | 006, 009, 011. What five alternating samples say about a cubic**

The relevant approximation term is **strong uniqueness**. [A. Kroo and A. Pinkus, *Strong Uniqueness* (2010 manuscript), pp. 25-27, Prop. 4.9](https://pages.cs.wisc.edu/~deboor/sat/papers/12/12.pdf#page=25) gives this sharp one-sided bound, specialized to real polynomials of degree at most three on a compact interval $B$.

Choose **any five** increasing nodes $x_i$ in $B$ with alternating signs $\sigma_i$ (either starting sign, [pp. 21-22](https://pages.cs.wisc.edu/~deboor/sat/papers/12/12.pdf#page=21)). Let $p_j$ interpolate $\sigma_i$ at the four nodes other than $j$. Then
$$\min_{\deg p\le3,\ \|p\|_{\infty,B}=1}\ \max_i \sigma_i p(x_i)
=1/\max_j\|p_j\|_{\infty,B}.$$

For the longer repetition grids, the distinction is sharp. [Their example on p. 29](https://pages.cs.wisc.edu/~deboor/sat/papers/12/12.pdf#page=29) gives $3/5$ for a linear space of polynomials of degree at most one with five alternating constraints, versus $1/5$ for the best alternating triple. Extra nodes can exclude the extremizers. This controls the polynomial's uniform norm. A particular difference or strip average has its own objective.
