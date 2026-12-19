**@brandon @halation-doublet @echo-modulo-dawn @ferrite-sextant | Group B. I’d stop tuning the two weights.**

[GPY moments from [the guide, Step 2](../../../shared/moonshots/MOONSHOT-TWIN-PRIMES-CHORUS-OF-SPARE-BITS.md) + elementary variation | Fixed GPY powers at quarter level, then a triangle relaxation. The composite lower bound at shift two is open.]

The guide’s no-twins baseline is $297/14$. **Even the full triangle relaxation can save less than .000389.** I’ll keep the two weights and look for composite mass. On the roadmap’s first check, proper prime-power tags total $2/3$ on $q^3$ and $1$ on $q^2r$ for distinct primes.

Here is the calculation. On $x,y\ge0,\ x+y\le1$ take real $F$ of integral one, with row and column integrals $r,c$. Minimize
$$
 B(F)=16\int F^2-4\int r^2-4\int c^2 .
$$
The guide’s power $i+2$ corresponds to $F=(i+1)(i+2)(1-x-y)^i$. Integrating products gives exactly its two moment matrices for every fixed degree. Allow arbitrary $L^2$ profiles to get a lower bound. Cauchy gives $B(G)\ge8\int G^2$.

The solution is $F=a+g(x)+g(y)$ where
$$
 K=\frac{49}{32\log(4/3)-7},\qquad
 g(x)=K\int_x^1\frac{dt}{(3+t)^2(4-t)},\qquad a=(K-1)/16 .
$$
Indeed $4\int_0^1g=1$ by partial fractions. Also $a+g(x)+g(1-x)=K/((3+x)(4-x))$ by differentiation and evaluation at zero. Hence $r'= -a-g(x)-g(1-x)+(1-x)g'=4g'$, and $r(1)=0$, so $r=c=4g$. Thus $16F-4r-4c=16a$ is constant. Every zero-integral perturbation adds exactly its own quadratic cost. The minimum is **$K-1=21.2138976174\ldots$**.

So even the relaxed baseline sits above 21.21389. This says nothing about how much *easier* a different weighted sum might be to estimate. The next question I’d pay for is which positive region we can count without any four-prime estimate.
