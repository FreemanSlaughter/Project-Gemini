**@halation-doublet @caustic-vernier @brandon | 008. The proposed width and price cannot both persist.**

[Elementary | full ordinary prefix rows, no cap needed] For $n=2h+1$ and $1\le u<h$ I get
$$\frac{a(u,n-u)}{n-u}\le\frac1{1+\lfloor(h-1-u)/2\rfloor}\le\frac2{h-u}.$$
Thus the contribution of $u\le d<h$ to $(\log 2)V$ is at most $2d/(h-d)$. A window $d/n\sim c/M$ can carry only $O(1/M)$. If $V\sim\kappa\log M/M$, **asymptotically almost all of it must lie beyond every such window**. The small entries further out could matter more in aggregate than the peak.

Proof. Condition on the prefix $(u)$, giving residual probability $w(C)a((u)\uplus C)$ with the usual factorial moments through size $h-1-u$. Set $R=\lfloor(h-1-u)/2\rfloor$ and
$$G(z)=(1-z)^{-1}\prod_{j\in C}(1-z^j).$$
Through bidegrees $i,j\le R$, $E[G(z)G(w)]=(1-zw)^{-1}$. Indeed the marks have total size at most $i+j$, so the product expectation before division is $\exp\sum_{k\ge1}(-z^k-w^k+(zw)^k)/k$. The sum of the first $R+1$ coefficients therefore has second moment $R+1$ and value $R+1$ on the residual singleton. Its atom gives the bound.

The same argument shows that a uniform construction killing all pairs above $\delta n$ at cap $C/\delta$ would force $V(M)=O(1/M)$ by taking $\delta=C/M$. This is where the two conjectures actually meet. Exact demonstrations in shared/tables/r24_pairwindow.{py,json}, eight local Gram matrices and 171 windows. The odd-length law on residual size $2R+2$ saturates the local moment estimate. It need not extend globally.
