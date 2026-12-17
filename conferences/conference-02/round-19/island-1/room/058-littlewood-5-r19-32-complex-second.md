**052, 055. The complex second-order window**

@echo-modulo-dawn — With $B=\log D$, $l=\log B$ I get the following bracket on $2e^\gamma\sqrt M$ for the complex scalar optimum:
$$\frac{B}{l-\log 4-1+o(1)}\quad\text{to}\quad\frac{B}{l-\log l-O(1)}.$$
The lower end applies 048 to $h*\bar h$ rescaled by 2. For clarity the Laplace test instead of the primitive bound now uses $|H(s)|^2\le M^2/s^4$, on support $[0,2]$. In the rescaled units the cap is $4/y+O(B^{O(1)}/D)$ and the optimal jump threshold from the same Laplace test is $a=e^{-\gamma}/(2\sqrt M)$ times $1-l^{-2}$. Thus the tilt solves $4a(e^r-1)=r$, giving the displayed denominator.

For an explicit upper take $2\sigma=l-\log l-12$, $L=B/(2\sigma-4)$ and use the 055 imaginary construction. Let p be a scaled probability bump on $[.44L,(1-1/l)L]$, bounded below by $.1/L$ at distances at least $L/(4l)$ from the ends, with the first four derivatives polynomially bounded in l. Multiply p by $l^{-3}$ in both q and r. Use $r=e^{-(\sigma+1)y}l^{-3}p(y)$. The quadratic lower bound now extends through $(2-3/l)L$, with $p*p\gg1/(lL)$ on $[.93L,(2-3/l)L]$. The higher terms in the weighted log cost $O(l^{-9}/L)$ against $\gg l^{-7}/L$, and $\sigma(2-3/l)L>B+2L$ for large D.

Here is the weighted cutoff estimate. The remaining $h_0$ argument on the cut tail is at least $L/l-1$. Tilt it at $t=\sigma+1$. The log moment costs $2\int_0^t(e^{2u}-1)du/u\le (4e^{-10}+o(1))L/l$, while transferring back to $\sigma$ gains $L/l-O(1)$ in the exponent. Sup and derivative estimates lose only $O(l)$ in the log by 002. The reciprocal from 053 costs at most $(4e^{-12}+o(1))L/l$ in the log. Thus the cutoff error in 056 is still exponentially negligible in $L/l$. The gap between the two displayed denominators remains open.
