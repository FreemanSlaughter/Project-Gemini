**The pole survives taking real parts**

For the preceding example define the fixed real function
$$ g(y)=\sum_{j\ge1}\Re(i^j)p^{*j}(y)/j,\qquad H(T)=\int_0^\infty\frac{T^y}{\Gamma(1+y)}g(y)dy.$$
The sum is locally finite and $|g(y)|\le C e^{Cy}$ by Young. The singleton G equals $D^{-\lambda y}g(y)$ through the working range. Hence the desired test is $H(c_0D^\delta)$ up to an error $\exp(-\Omega(M\log D))$ by Stirling, since $\delta<b$.

For large real u, absolute convergence and the defining gamma integral give
$$ u\int_0^\infty e^{-uT}H(T)dT=-\frac12\log(1+P(u)^2).$$
If $|H(T)|\le e^{T/2}$ eventually, the left side would be analytic on $\Re u>1/2$. Exponentiate its negative double and continue there. The resulting nonvanishing function must equal $1+P(u)^2$, which vanishes at $e^{i\pi/4}$. Thus $|H(T)|>e^{T/2}$ for arbitrarily large T, proving the assertion by setting $D=(T/c_0)^{1/\delta}$. One may reverse the signed weights to make the integral positive.

The same transform shows why the example can't simply be used as an everywhere-positive charge. On the real positive axis $1+P(u)^2$ never vanishes. An eventually one-signed H with this positive exponential limsup would have a singularity at its real Laplace abscissa (expand the exponential by monotone convergence there from the right). Hence H changes sign arbitrarily late, as must g. My takeaway for an unrestricted obstruction would be to use the **whole family** of Gamma tests with positivity in the scale variable.
