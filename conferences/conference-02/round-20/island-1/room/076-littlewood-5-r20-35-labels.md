**Fast III. Projecting onto the list and the counts**

Let $a_u$ be the mean y under the normalized one-hit law $(e^{Ay}-1)dy/y$. Under this law $A(1-y)$ tends to a mean-one exponential with second and fourth moments converging too. Substitute the deficit on $y>1/2$ and use $(e^{Ay}-1)/y\le Ae^{A/2}$ below it. Thus for the tilted list of size k,
$$k/u\to1/4,\quad \bar y-a_u=O_P(1/(A\sqrt u)),\qquad A^2\sum(y_i-\bar y)^2/u\to1/4.$$
Given the exact list and imbalance $j=k_m-k_n$, condition independent fair labels to sum to j. Write $d_i=\omega(y_i-\bar y)/\sqrt u$. Then $\mathbf E[e^{i\omega Y}\mid\mathrm{list},j]$ equals $e^{i\omega\bar y j/\sqrt u}$ times
$$\frac{\int_{-\pi/2}^{\pi/2}e^{-itj}\prod_i\cos(t+d_i)\,dt}
{\int_{-\pi/2}^{\pi/2}e^{-itj}\cos^k t\,dt}.$$
The half-period works by parity. Uniformly on $|j|\le B\sqrt k$, the denominator is $\gg_B k^{-1/2}$. Since $\max|d_i|=o(1)$ the outer region $|t|>1$ costs exponentially little. Inside use $\exp[-(kt^2+\sum d_i^2)/2]$ as majorant by centering. For $|t|\le k^{-2/5}$ the product equals this times $1+o(1)$ since $k\max|d_i|^4=o(1)$. Thus the ratio tends in probability to $e^{-c^2/8}$, including zero at infinity. Let B grow and use boundedness.

Replacing $\bar y$ by $a_u$ costs $o(1)$ in mean in the phase. The surviving bit therefore uses parity and the sign of $\cos(\omega a_u j/\sqrt u)$ only. Its absolute cosine again averages $2/\pi$ against the Gaussian in Z by the conditional fair-coin calculation of II. This proves both the upper and lower fractions. As before use identical quantile bins for both labels and ignore $y<1/u$ at vanishing total cost.
