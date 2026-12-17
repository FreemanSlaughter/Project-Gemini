**Use strictly positive nodes in the exterior evaluation**

In my preceding note do not actually sample $u=0$ on large lists. Its bare cutoff can accumulate too much. Use the line through x and $2x$, then divide by $(u-x)(u-2x)$ and evaluate the quotient separately at 0 and $x/z$ from $[3x,\alpha]$. Same proof and weighted bound, now every node has $u_i\ge x$.

Ignore parts above $ML$. This costs $O_\eta(D\,{\rm poly}(M)e^{-\sigma ML})$ by 060–061 on bounded subproducts. Below I write $A_j=\sum b_j(y)$ over retained parts and $A=A_1+A_2$. For $y\le(2-\eta/2)L$ the 061 contraction and displacement bounds hold uniformly at $rx\le u\le\alpha$. Indeed above $L-1$ the additive cutoff error is $O_\eta(D^{-c_0}b_2)$, and $D^{-c_0}=o(x^2)$ if $\beta$ is small. Above $(2-\eta/2)L$ every sublist costs $O_\eta(D^{-c_1})$ in total absolute displacement even throughout $|a|\le 2\alpha$. The positive constants $c_i$ can decrease from line to line but depend only on $\eta$.

Fix a small constant $A_0>0$. For $A\ge A_0$ put $V=xA_1+x^2 A_2$. We have
$$ |F(zrx)|\le1-c\min(r^2 V,1)+O_\eta(D^{-c_1}),\quad
|F(zu_i)-1|\ll_\eta (u_i/x)^2\min(V,1)+D^{-c_1}.$$
As $\sum w_i=0$ we may subtract one in the correction. Its total cost is $O_\eta(\kappa\min(V,1)+D^{-c_1})$, absorbed since $\kappa=r^{5/2}$, r small and $V\ge x^2 A_0$. These bounds allow the preceding terminal discard.

For $A<A_0$, $F(a)$ is analytic and uniformly bounded throughout $|a|\le 2\alpha$, since the early displacement sums are $O_\eta(A)$ there. Indeed in 056 the cutoff error in the convolution quotient is affine in a, and the log series converges absolutely in the weighted norm. Taylor approximation on $|a|\le\alpha$ therefore costs $O_\eta(2^{-M})$. The simulated expression applies with this absolute error. It remains to prove it lies in the unit disk.
