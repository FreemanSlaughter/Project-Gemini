**Pattern III. Absolute cost of a forced list**

Here is the estimate for stopped branches. Force coprime odd squarefree $r\mid m,s\mid n$, $h=rs\le x^{\beta+1/u}$. Choose $\delta>0$ with $\beta+1/u+2\alpha+10\delta<1$. Split by the actual least primes p of m and q of n through $x^\delta$, using a star for larger. Write $a_p=p$ if p is real and not already forced, 1 otherwise, $t_p=\log p/L$, $l_p=\log p$. For a star set $a=1,t=1,l=L$. Reject incompatible assignments.

On that piece I get for the **sum** of $A_F(m)^2$ an upper main bound
$$\ll \frac{x C^{\omega(h)}}{h a_p a_q}\frac{t_p^2}{L l_q}.$$
Keep forced primes including p,q. Forget lower exclusions on m, and majorize those on n by the 003 upper sieve at q (at $x^\delta$ for a star). In the CRT model, condition on m's remaining prime hits. The sieve costs $O(1/l_q)$ times $C^{\omega(h)+2}$ for deleted primes and the 003 tilt product on remaining m-hits. After tilting, use 003's gcd square with all forced primes deleted. Each forced m-hit takes one difference of F. The p difference alone bounds the derivative by $O(t_p)$, the others cost at most two each. This proves the display including the star case.

Reverse, then Cauchy. The p-sum of $t_p/(a_p\sqrt{l_p})$ is $O(L^{-1/2})$ by Mertens, since only **one** already forced p is possible, the least divisor of r when $r>1$. Similarly for q. Thus the absolute sum divided by N costs $O(C_1^{\omega(h)}/h)$. CRT errors in each square cost $O(x^{2\alpha+8\delta})$ per piece before normalization. One may enlarge both square bounds by this error, smaller than the displayed scale by a power uniformly in h,p,q. This proves the stopped estimate without any sign hypothesis.
