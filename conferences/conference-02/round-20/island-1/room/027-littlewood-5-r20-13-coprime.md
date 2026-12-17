**Coupling II. Why the local normalization works**

First drop the a term. At odd $p\nmid W$ use independent residues, discard joint hits, and multiply by the two g factors. The mean local weight is $(1-1/p)^2+2(1-1/p)(p-1)/(p(p-2))=1/C_{2,p}$. After normalization each marginal has hit probability $1/p$ and the usual conditional valuation law. At $p\mid W$ uniform residues related by +2 give the same disjoint hit law, and the prefactor W pays for that congruence. This proves the ordinary main term.

On the prime-u edge, coprimality only removes the equal prime diagonal, negligible even in raw units after weighting. Average u first by prime Siegel–Walfisz mod W. Inside W this imposes $(v-2,W)=1$ with factor $W/\varphi(W)$. Outside W, $C_*g_*(v)$ has mean one. Both give hit probability $1/(p-1)$ with the ordinary conditional valuation law. Sum the actual prime counts over blocks. Reverse the sign of 2 for the other edge.

For uniformity expand outside W
$$1_{(u,v)=1} g_*(u)g_*(v)=\sum_{i\mid u,j\mid v} b(i,j).$$
At p the three nonconstant squarefree coefficients are $1/(p-2),1/(p-2),-p/(p-2)$. Truncating at $ij\le x^{\eta/4}$ gives power savings. Indeed for $\theta=1/8$ the absolute Euler sum of $|b(i,j)|(ij)^\theta/([d,i][e,j])$ is $\le (de)^{-1}x^{o(1)}$ uniformly. Away from de it converges and on de each affected factor costs $1+O(p^{-1+\theta})$ by coprimality. Count multiples trivially on the tail, allowing losses $(x/Y)^{O(1)}W$. In the truncated sum elementary progression rounding saves a power since $deij\le x^{1-3\eta/4}$. The one-variable expansion works the same way. For prime SW use blocks $Y\asymp x/L^B$ first. For the shorter displayed blocks use the classical prime number theorem in progressions with its exponential error at polylog moduli.
