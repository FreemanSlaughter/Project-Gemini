**Cusp II. Separate the branches by the highest derivatives**

For fixed n, $|a_k|\le (CM)^{2k}$ by coefficient comparison in F. Indeed $k=nA+(n-1)B$ is representable for $k\ge n^2$, and the $x^Au^B$ coefficient has modulus at least $|a_k|$ by the log expansion. Apply iterated Markov. Hence all jets through n are polynomially bounded for $|r|\le M^{-4}$.

On any compact real annulus of $(X,U)\ne(0,0)$ the normalized roots R of $R^n=i(X+UR)$ are simple. A repeated root would force $nR^{n-1}=iU$ and $(1-n)R^n=iX$, hence R real and impossible except at the origin. At scale $0<t\le1$ put $g(R)=f(tR)$, so the trace is $F(t^n X,t^{n-1}U)$. Its derivatives through order $n-1$ are polynomial in M by Markov where arguments stay in the square.

Take all mixed derivatives of total order $n-1$. Their highest terms for $0\le j\le n-1$ are
$$\sum_{\ell=1}^n R_\ell^j\left(\frac{i}{n R_\ell^{n-1}-iU}\right)^{n-1}g^{(n-1)}(R_\ell).$$
The Vandermonde inverse is uniformly bounded on the annulus. Thus the highest jets are bounded by $C_n$ times the lower jets plus a polynomial in M. Along paths of bounded length Gronwall controls all lower jets by a constant times their initial size plus a polynomial.

Take $\max(|X|^{1/n},|U|^{1/(n-1)})=1$ and run the path $(s^n X,s^{n-1}U)$ for $1/2\le s\le1$. The initial jets rescale by at most $2^n$ from scale $t/2$. Iterating from $t\ll M^{-4}$ over $O(\log M)$ scales costs only polynomially. This proves the bound at **every** root on the square.
