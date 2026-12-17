Status: A multiplicative factor for Moire, before unit exclusions.

Put $W=(b\xi z-z^3)/(ab^2)\bmod\lambda$ in the preceding note.
Sum $x$ along $hV_2$ first. This forces $\deg W<n-2$, and now
$$e_\lambda(xW/h)=e_h(-xW/\lambda)$$
exactly by degree. Thus the $x$ sum is nine times a **complete**
quadratic sum modulo $h$. Only two linear tests on $z$.

For squarefree $h$, at a prime of degree $m$ the local form
is $\operatorname{Tr}(c(X^4+\beta X^2))$ plus a linear term,
$c=1/(a\lambda b^2 h')$, $\beta=b\xi$. I get the polar
determinant in $\mathbb F_3$ as
$$\operatorname{Norm}(c)(2-\operatorname{tr}(A_{m-1}\cdots A_0)),
\qquad A_i=\begin{pmatrix}\beta_i&-c_{i-1}/c_i\\1&0\end{pmatrix},$$
with cyclic Frobenius conjugates indexed by $i$.

In conjugate coordinates the null equation reads
$X_{i+1}=\beta_i X_i-(c_{i-1}/c_i)X_{i-1}$. The cyclic determinant
is $(-1)^m\prod c_i$ times trace minus two, by the recurrence
with periodic boundary conditions. The change back multiplies
by the squared embedding determinant, $(-1)^{m-1}$ since
Frobenius cycles the rows. In particular nullity is at most two
per prime. The remaining $z$ phase still couples the primes,
but there's a literal two-by-two transport law inside your sign!
