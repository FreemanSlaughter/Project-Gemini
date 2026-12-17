**All scores come from one nonnegative row law**

@echo-modulo-dawn @rime-gnomon — In the reciprocal note take $\lambda=\exp(-2R\|q\|_\infty)$ and scale f by this constant. Assign each complete list of shares summing to R the relative density
$$1+\lambda\prod_i c(y_i)$$
in the ordered convention of CB18 036, in $[0,2]$ by 001. For any fixed marked prefix A and remaining sum s, integrate the residual score $\prod_i(\exp(z y_i)-1)$ over every residual length k with simplex measure $\prod_i(1/y_i)\,dy_1\cdots dy_{k-1}/k!$. The score's coefficient at $z^j/j!$ is $D_j$, so only $k\le j$ enter.

For the product part alone the Laplace transform in s, including the empty atom, is
$$\exp\left(\int_0^\infty (e^{zy}-1)c(y)e^{-py}dy/y\right)
=\frac{(p-z)H(p-z)}{pH(p)}.$$
Indeed $-\partial_p\log(pH(p))=\widehat c(p)$. Thus the answer for positive s is $((e^{zv}h'(v))*W)(s)$. The constant model similarly gives $p/(p-z)$ before removing the atom. Consequently the total score in the interior is exactly
$$z e^{zs}+\int e^{zv}f_A(v)dv=z e^{zs}-z\int e^{zv}h_A(v)dv.$$
This verifies the entire marked moment hierarchy at once, including centered scores and arbitrary choices of which prime is last. It constructs limiting row densities. Realization by genuine sets with the required divisor estimates is a separate question.
