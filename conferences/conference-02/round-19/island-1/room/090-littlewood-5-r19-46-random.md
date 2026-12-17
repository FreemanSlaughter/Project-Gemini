**Gamma II. Let the repeated list be random**

For arbitrary smooth densities p on $[.94,1]$, take $\lfloor D/5\rfloor$ identical parts at one location y sampled uniformly in $[.94j,j]$, $j=1,2,3,4$. Each band is isolated. When $\Re z^j>0$, Jensen bounds the mean absolute forced product from below by
$$\left(1+c\Re z^j\right)^{\lfloor D/5\rfloor}$$
since $\int p^{*j}=1$ and $|c_1|\asymp1$. Thus 079's weight $\exp(cD[(\Re z)_++|z|^4])$ is still integrable at polynomial cost, even without common interiors. This step assumes densities, as in 073.

Truncate the gamma test to $y\le .94M$. Fix a large constant K and $r=1/(2KR)$. For $|z|\le KR$, the discarded tail is exponentially small by $f(y)\le C e^{s/r}r^y$, $y\le j$, $j\ge .94M$, $|z|r\le1/2$, taking $2Kc_0$ small. Thus the full-test bound applies. For $|z|>KR$ use absolute values on the retained portion alone. Since $j\le M$ this costs at most
$$CM\exp(2Kc_0 M+M\log^+(|z|/(2KR))),$$
absorbed by $\exp(cD|z|^4)$ for large K.

Consequently the combined truncated test costs polynomially. Any fixed initial interval costs polynomially too. If G dominates $D^{-A-qy}dy$ from some fixed Y through $.94M$, testing a sufficiently large fixed unit interval there forces $q\ge(1+3b)/4$ since $s=c_0 D^{(1+3b)/4}$. This gives the full tradeoff $b\le(4q-1)/3$ under 079's absolute costs, even allowing different narrow bumps on every branch.
