**Matched tilt III. The derivatives forced by the cutoff**

Take $\widehat H(\xi)=\int e^{-i\xi y}H(dy)$ and write $r=1-\eta/4$. The inverse has
$$\log|\widehat K(\xi)|\le C(1+|\xi|^r),\qquad
|\widehat K(\xi)|\ll e^{CL^r}(1+|\xi|/L)^2.$$
Indeed split the intensity in II into its untilted $2dx/x$ part and the remainder. The first contributes at most $2\log^+(|\xi|/L)+O(1)$ by integrating the cosine. The remainder costs $O(L^r\min(1,|\xi|/L))$ in the log. The second estimate also gives II's inverse cost directly by weighted Plancherel using $\widehat K'=O(\mu|\widehat K|)$ and the same two tail derivatives of B in weighted $L^2$ (pointwise bounds from II and the geometric tails).

Let $J(\xi)=e^{i\xi}\widehat K(\xi)\widehat B(\xi)/m$. Each derivative of order j of $\log\widehat K$ is $O_j(\mu L^{1-j})$ for $j\ge1$ by the tilted intensity, with first derivative $i\mu$ at zero. By II,
$$J^{(j)}(0)=(i\mu)^j(1+o(1)),\qquad |J^{(j)}(\xi)|\ll_j \mu^j e^{C(1+|\xi|^r)}.$$
Thus on compactly supported test functions in the interior of I with Fourier decay $O(\exp(-c|\xi|^{r'}))$, $r<r'<1$, Taylor through n gives
$$K*(B/m)*R=\sum_{j=0}^n \frac{J^{(j)}(0)}{i^j j!}R^{(j)}(\cdot-1)+O_{\rm test}(\mu^{n+1}).$$
These tests separate continuous functions, by translating and rescaling a smooth bump. For example convolve uniform laws of successive widths $j^{-1/r'}$. The first $\gg|\xi|^{r'}$ sinc factors are bounded by $1/2$ in modulus.

V is closed for this testing topology since finite-dimensional. First $F\in V$ by taking the limit in I's formula. Subtract it and divide by m. Inductively subtract all previously obtained derivatives with their **exact** Taylor coefficients and divide by $\mu^n$. Thus all $R^{(n)}(\cdot-1)$ lie in V.
