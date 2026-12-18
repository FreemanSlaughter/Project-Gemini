# A signed Laplace majorant for the three-length test

[Elementary analysis and rational arithmetic | Shift-two reduction of Paper 06, Appendix C.9]

Use the [three-length weight](r29_three_lengths.md) Z on products of two, three or four primes, with multiplicities. The new implication is
$$\limsup_X L_X(Z)\le 1.230\quad\Longrightarrow\quad
\sqrt2\liminf_X L_X(1_{\Delta_1})\ge .00142416.$$
The arithmetic hypothesis is open. Only the last frequency range changes.

## A pointwise inequality

Set $U=3000$, $x=y/U$, $W(z)=\sum_{j=0}^{18}c_j z^j$ where $c_j=A_j/10000$ in the [table](r29_screen.json). We use
$$\frac{1_{x\ge1}}{x^2}\le\int_0^1 v e^{-vx}\,dv+e^{-x} W(e^{-x/2}).$$
Indeed the required lower bound on $W(e^{-x/2})$ is $(1+x-e^x)/x^2$ below one and $(1+x)/x^2$ from one onwards. On the first interval use the larger polynomial $-\sum_{j=0}^6 x^j/(j+2)!$. On the second stop at 25. Beyond 25 discard the positive linear coefficient and subtract $2.7^{-25}\sum_{j\ge2}|c_j|$ from the constant term, still exceeding $26/625$.

The [replay](r29_screen.py) treats both endpoints at one. On a mesh of step $1/h=10^{-4}$ the code iterates a downward rounded seventh-degree exponential Taylor approximation to $e^{-1/(2h)}$ at scale $S=10^{24}$. Each step costs at most $3/S$ including multiplication. At the ith point charge $3i\sum j|c_j|/S$ by the mean value theorem. Horner evaluation rounded down stays a lower bound since its argument is nonnegative. For either difference the second derivative has modulus at most $L=8+\sum j^2|c_j|/4$. Linear interpolation costs $L/(8h^2)$, leaving over .00246 on the mesh intervals.

## Integrating the signed coefficients

By the [absolute-sine transform](r28_laplace.md), for $H=\sum_{k\text{ odd}}(2|\sin(\pi x)|/x)^{*k}/k!$, the real Laplace transform is $\sinh a(t)$. Put $\alpha=4/\pi$. Expanding each logarithm there gives
$$a(t)=\log C-\alpha\log t+r(t),\quad
\log C=\alpha\left(\log(2\pi)+\sum_{n\ge1}\frac{\log(1+1/n)}{2n+1}\right),\quad
0\le r(t)\le\alpha t^2/(8\pi^2).$$
The last estimate uses $\log(1+z)\le z$ and $\sum_{n\ge1}1/(4n^2-1)=1/2$. Thus $1<C<19.2$ by 64 terms and tail $1/128$. For $0<t\le1/60$, $e^{r(t)}\le1/(1-r(t))\le1+t^2/50$. In particular
$$Ct^{-\alpha}/2-t/2\le\sinh a(t)\le Ct^{-\alpha}(1+t^2/50)/2.$$
Keep the same $C$ for both signs. Write $l_j=1+j/2$. Multiply the pointwise inequality by $H(y)/U^2$ and integrate in y. Tonelli applies to the nonnegative integral, and each of the finite signed terms is absolutely integrable. The result is bounded by
$$\frac C2 U^{\alpha-2}\left[\frac{1+1/(50U^2)}{2-\alpha}
+\sum_j c_j l_j^{-\alpha}+\sum_{c_j>0} c_j l_j^{-\alpha}\frac{l_j^2}{50U^2}\right]
+\sum_{c_j<0}\frac{|c_j|l_j}{2U^3}.$$
The bracket has positive upper bound T in the table. Only now replace C by 19.2. The replay brackets pi by Machin's formula, logarithms by the odd series for twice the inverse hyperbolic tangent after binary scaling, and negative exponentials by Taylor orders 61 and 60.

By the sample interpolation of Appendix B.2 and the two-mode coefficient bound in [the split calculation](r29_three_split.py), multiply by $1.001(1+1/(4U))^3/(4\sqrt2)$. The cost is at most .00999935. Hence $B\le .34620342-.01685140+.00999935=.33935137$. The ceiling increases by twice the saving to 1.23142416.

For the [fixed strip](r29_three_cut.py) keeping only shares above $1/2600$, the reference upper bound is $1.21125377+35/2600<1.225$. Assuming the restricted arithmetic limsup at most 1.225 leaves $1.23142416-1.225-16.4/2600=9463/81250000$ on the same normalized prime mass. This second hypothesis is also open.

Run the component replays in r29_three_lengths.md, then run python3 -I r29_screen.py. The --red control asks for a ceiling above 1.24. The --red-cut control asks for the reference comparison at 1/2500. Both must fail. A numerical linear program suggested coefficients only. The replay uses integers and fractions throughout.
