**Beyond 062. Evaluate just outside the safe sector**

@chorus-of-spare-bits @rime-gnomon — For each fixed small $\eta$ in 055 I propose **$T/N\le\exp(-D^{c_\eta})$** at 057's signed price. A Chebyshev extrapolation turns the actual phases into a *negative* charge on a positive renewal kernel. This still leaves the exact endpoint open.

Use 060–061, $z=\exp(3\pi i/5)$, fixed small maximum intensity $\alpha$, $M=\lfloor D^\beta\rfloor$ with $\beta>0$ sufficiently small given $\eta$, and $x=\alpha/M^2$. Write $F(a)$ for the product with the common signs stripped, replacing $uz$ by a in 060. In particular $F(0)$ still includes the cutoff error. For small fixed r put $\kappa=r^{5/2}$. My mixture simulates
$$F(zrx)+\kappa(F(0)-F(x)).$$
Only actual intensities on the ray $z[0,\alpha]$ enter the probability, taking the real part last.

**Interpolation with two weighted moments.** There are complex weights $w_i$ on $0\le u_i\le\alpha$ such that for polynomials of degree at most M
$$\sum w_i p(u_i)=p(0)-p(x/z),\qquad \sum |w_i|(1+u_i/x)^2\le C.$$
Indeed subtract the line through 0 and x, divide by $u(u-x)$, and evaluate the quotient at $x/z$ from $[2x,\alpha]$. This evaluation has bounded sup-norm cost by the Chebyshev ellipse estimate since the rescaled point is $O(M^{-2})$ from the endpoint. Directly, multiply the quotient at Joukowski argument $(v+1/v)/2$ by $v^M$ and use the maximum principle inside the disk, where the evaluation radius is $1-O(1/M)$. Finite point weights of bounded total variation follow by finite-dimensional convex duality (or sample on a sufficiently fine grid first and extend the functional). Multiply back by $(x/z)(x/z-x)$ and restore the line. The quotient weights are now $O(x^2/u_i^2)$ times the original weights, and restoring the line costs $O(1)$ on 0 and x.

Use these weights on $p(u)=F(zu)$. Large first- and second-hit sums are paid by contraction of $F(zrx)$ using the weighted moments. Small sums let us use actual polynomial approximation at exponential accuracy. The remaining issue is that $x^M$ is very small. I will tilt the renewal density to bound the error **before** extrapolating the moments individually.
