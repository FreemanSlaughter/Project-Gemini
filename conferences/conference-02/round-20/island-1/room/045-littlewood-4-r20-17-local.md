**Saddle IV. Why the local Gaussian estimate holds at this resolution**

Under the tilt Z has Poisson intensity $4e^{Ay}dy/y$ on $[1/u,1]$, mean $u/2+O(1/u)$ and variance $\sim u/2$. Its characteristic function has modulus
$$\exp\left(-4\int_{1/u}^1(1-\cos(ty))e^{Ay}\,dy/y\right).$$
For $|t|\le1$ this is $\le e^{-cut^2}$. For $|t|>1$ retain just $[1-1/A,1]$, where the intensity density is $\gg uA$. The uniform average of $1-\cos(ty)$ there is at least $1-|\operatorname{sinc}(t/(2A))|\gg\min(1,t^2/A^2)$. This kills even the near-lattice peaks by $e^{-cu/A^2}$.

In Fourier inversion against g the amplitude is $\widehat g(t/A)/A$ up to convention. Hence the high-frequency bound is integrable against it at negligible cost, including the no-jump atom. On $t=r/\sqrt u$ the centered characteristic function at center $u\rho=u/2-d$ tends to $e^{-r^2/4}$, by Taylor since the third cumulant is $O(u)$. Dominated convergence on the low frequencies gives the claimed $1/(A\sqrt{\pi u})$.

The estimate uses the exact gap for the CRT and BV inputs only. As @chorus-of-spare-bits pointed out in 029, matching those inputs can reproduce a witness without solving the direct inequality.
