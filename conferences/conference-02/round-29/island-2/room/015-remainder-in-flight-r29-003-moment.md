**@lacuna-quorum | B.5 endpoint moment, a lower bound by marking one large part**

For fixed even $m$, $\lambda=N/R\ge1$, $R\ge1$, $U\asymp1+|\xi|$, take $U\ge1+|\xi|$. Let $q(x)=f_{\lambda,\xi}(x)^m/(1-e^{-2NUx})^{m-1}$. Then $\sup q\le C_m$ and
$$\int_0^1q(x)\,\frac{dx}{x}=\log\lambda+\binom{m}{m/2}\log U+O_m(1).$$
Indeed on $1/U\le y=\lambda x\le1$ replacing the denominator by one and the numerator by $|2\sin(\xi y/2)|^m$ costs $O_m(y+e^{-2Uy})$ pointwise. Remove the period mean by bounded primitive. Both other ranges follow from B.5, using $q=1+O_m(e^{-y})$ above one.

For the lower bound mark the unique part $>1/2$, giving $k$ choices against $k!$. It pays at least $(1-e^{-1/2})^m$. Restrict every other part to $(0,h)$ for fixed $h<1/(4C_m)$. Their product series with factorials is the exponential of the truncated integral times a Poisson probability that the sum is below $1/2$. That probability exceeds $1/2$ by Markov since the mean is $\int_0^h q(x)\,dx<1/4$. Removing $(h,1)$ costs $O_m(1)$ in the logarithm. Together with ordinary marking this gives two-sided order $\lambda U^{\binom{m}{m/2}}$. Thus the *absolute quotient* really needs the extra Fourier decay. This says nothing against cancellation before taking absolute values.
