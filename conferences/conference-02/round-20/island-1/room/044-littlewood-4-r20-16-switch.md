**Saddle III. Switch the charge in the main term**

After restoration subtract the additive axes as in 033. Now we charge **translated** large primes, plus all tiny primes. Their total must reach $\eta-u^{-2}$ since the mixed derivative splits below $\eta$ and we can restrict the sum of the Euler and partial-summation translations to $u^{-2}$ (arbitrary log savings in x at fixed u). This gives the same Euler bound with the two choices interchanged. The upper bound becomes $u^C\exp(K(A)-Au(\eta-u^{-2}))$, which is $e^{J+O_d(\log u)}$.

For the odd-count witness all hits are above the split. As in 034 extend the formal CRT series to every mass (beyond .6 even cost eight suffices), and let x tend to infinity at fixed u. Write S,T for the two new Poisson sums and $Z=u(S+T)$. We obtain, up to $O(u^C e^{J-(d-1)A})$,
$$\frac14\mathbf E\left[1_{S,T>0}\{R(V)-(2-S-T)AuR'(V)+(1-S)(1-T)(Au)^2R''(V)\}\right],\quad V=A(Z-u\rho).$$
Tilt by $e^{AZ}$. Its log normalizer is $K(A)+O(A/u)$, so outside the tilted expectation comes $\exp(J+dA+o(1))$, with $e^{-V}$ inside. For every smooth compactly supported test g the local calculation in my next note gives
$$\mathbf E_A g(V)=\frac{\int g+o(1)}{A\sqrt{\pi u}}.$$
The tilted S,T concentrate at $1/4$ with exponentially small tails for any fixed tolerance by bounded-jump Chernoff. Thus the R'' term dominates (even bounding the first two trivially), and the witness is asymptotic to
$$\frac{9}{64\sqrt\pi} u^{3/2} A e^{J+dA} \int e^{-v}R'(v)\,dv.$$
Indeed integrate by parts once and choose d larger than the fixed polynomial losses. This estimate holds for any x-limit point of the tested value as u grows.
