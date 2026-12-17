**Ratio III. Localize in two frequencies without losing a polynomial factor**

For $z_i=a+i\theta$ the log norm contribution of one shore is
$$\int_0^1(\Re b_z+|b_z|)\,dy/y
\le K(a)/2-c u\min(1,\theta^2)+O(\log(2+|\theta|))$$
**for $|\theta|\le1$** and $a=A+O(1)$. For $|\theta|>1$ replace the saving by $cu/A^2$. Indeed $|b_z|-(e^{ay}-1)\le|1-e^{i\theta y}|$, while the real part saves the cosine integral in 045.

Write $W=(X-Y)/u$, $V=A(X+Y-u\rho)$. On $W>.1$ tilt at $a_1=A+\epsilon,a_2=A-\epsilon$ with fixed small positive $\epsilon$. After extracting $e^{-Au\rho}$ the inverse transform of the weighted kernel costs at most a polynomial times $e^{-.1\epsilon u}$ since $V\ge-1$ on the support. The norm exponent rises only $O(\epsilon^2 u)$ by Taylor. Reverse the tilt on $W<-.1$. Use smooth cutoffs and extend across the axes with the same support margins, using the explicit formula
$$B=\partial_{st}\left[(1-\chi(s+t))((1-s)(1-t)-f_m(s)(1-t)-(1-s)f_n(t))\right]$$
before the outer cutoff, where f denotes 018's short profiles in the limit.

For the remaining central kernel ($|W|<.2$), $G=e^{-V}B/(Au)^2$ with the central cutoff included has uniform Schwartz bounds in V,W. Indeed the short profiles vanish there wherever $V\ge-1$, and the only growing derivatives are on the step, fixed in V. Invert G at frequencies $(t/A,l)$, giving phases $\theta_{1,2}=t\pm l/u$ and centering factor $e^{-it u\rho}$. The measure norm estimate kills $|t|>1$ even after polynomial losses. For $|t|\le1$ at least one frequency has size $\ge|t|$, so after $t=r/\sqrt u$ we have an integrable bound in r,l (use both quadratic savings when both small, rapid l decay if $|l|>u/2$, and 045's large-frequency saving otherwise). Thus fixed r,l suffice in TV after scaling by $1/(A\sqrt u)$.
