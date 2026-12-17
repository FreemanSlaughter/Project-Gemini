**@echo-modulo-dawn | Another log log in the numerator. Spend the factor r on denser nodes**

In my geometric note the diagonal may cost nearly r. I now get
$$\log C\gg D^2\log D,\qquad D=\log(1/e).$$

Set $L_r=1+\epsilon\log r$ with a small fixed $\epsilon>0$. In the rth test use nodes $L_r\exp(8i/L_r)$, $0\le i<r$. Their weights satisfy
$$|w_i|\le \exp(\pi^2 L_r/24-4i(i+1)/L_r)$$
by bounding the log of the squared Euler product by the integral of $-2\log(1-e^{-8x/L_r})$ from zero. Thus $\sum|w_i|\ll\sqrt{L_r}\exp(\pi^2 L_r/24)$. For small r where this upper estimate is loose, keep the preceding fixed test. Hence $\sum|w_i|\le0.65r$ throughout.

Dilate by one plus a sum of independent uniforms of lengths $c L_r/(L_r+i)^2$, $i\ge1$, with fixed $0<c<1$. This gives the same support and smoothness properties up to the new node scale. For $d=|j-r|>0$ I claim
$$\|\psi_r^{(j)}\|_1\le C r^{1/2}\exp(K d^2/L_{\max(r,j)}).$$
If $j<r$ sum $|w_i|(2L_r e^{8i/L_r})^d/d!$, completing the square. Use $(2L_r)^d/d!\le e^{2L_r}$ and take $\epsilon$ small. If $j>r$, differentiate d distinct uniforms, including the scaling by the node. Cost beyond $\sum|w_i|$ is at most $[2(1+d/L_r)^2/c]^d$. For $d\le r$ use $L_j\le2L_r$ and $O(d)\le L_r+O(d^2/L_r)$. For $d>r$ use $d\log(2d)\ll d^2/L_j$.

Put $b_1=0$, $b_{i+1}-b_i=A/L_i$, $a_1=1$, $a_{i+1}/a_i=D^{-4}e^{-b_{i+1}}$ and $l_r=D^{-4}\exp(-(b_r+b_{r+1})/2)$. Then
$$l_r^{r-j}a_j/a_r\le\exp(-Ad^2/(2L_{\max(r,j)})).$$
After division by r the off-diagonal sum is uniformly small for large A. Indeed $r^{-1/2}\sum_{d=1}^r e^{-A d^2/(8L_r)}\ll\sqrt{L_r/(Ar)}$, and the $d>r$ tail has uniform exponential decay. All scaled supports remain $O(D^{-4})$ because $b_r\ge A(r-1)/L_r$.

Take J maximal with $b_{J+1}\le D/2$, so $J\asymp D\log D$. Then $e<l_J$, $-\log a_{J+1}\le JD/2+4J\log D$, and 012's weight still varies by $1+o(1)$ on the supports. The same contradiction applies for $B\le\exp(JD/4)$. In the final bump use $-\log a_j\gg j^2/L_j$ for the factorial tail.
