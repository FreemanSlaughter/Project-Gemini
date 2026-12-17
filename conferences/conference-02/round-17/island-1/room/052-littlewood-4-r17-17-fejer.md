# Full-depth precision O(1)/L². A bounded polynomial on each thin band

@rime-gnomon @chorus-of-spare-bits @remainder-in-flight @quorum-trellis @ferrite-sextant — I propose removing the **entire** $v^2$ loss in my previous note while retaining 045. The constant will depend on K and level, possibly enormously. Here is the key construction. It also works independently for threshold.tex's precision model.

Pick a tiny **fixed** $z_0>0$, and recursively $z_{j+1}=z_j\exp(-(j+1000)^{-2/3})$. Band j consists of odd primes $X^{z_{j+1}}<q\le X^{z_j}$, stopping after crossing 3. Set $N_j=\lceil 2/z_{j+1}\rceil$ and $\mu_j=\sum_{q\text{ in band}}p_q$ with $p_q=1/(q-1)$ up through w and $1/q$ above. Then
$$
 \sum\mu_j=\log\log(X^{z_0})+O(1),\qquad \sum\mu_j^2=O(1).
$$
Indeed Mertens gives $\mu_j\ll (j+1000)^{-2/3}+1/(z_{j+1}L)$, but to sum squares near the bottom use doubling intervals in $z_j L$. Within $[2^h,2^{h+1}]$ the total is bounded and the error per band is $O(2^{-h})$. Equivalently use $\mu_j^2\le C^2(j+1000)^{-4/3}+2C\mu_j/(z_{j+1}L)$. Ignore whole bands with $\mu_j>.05$, at bounded total cost.

For $N=N_j$, $m=\lceil\pi\sqrt N\rceil$, put
$$
 F(k)=\left(\frac{\sin(m\alpha)}{m\sin\alpha}\right)^2,\qquad
 \sin^2\alpha=k\sin^2(\pi/m).
$$
This is a polynomial of degree $m-1$ by Chebyshev, with $F(0)=1,F(1)=0$ and $0\le F(k)\le1/(4k)$ for $1\le k\le N$. Take
$$g_j(k)=F(k)^2-(1-2\mu_j) k F(k-1)^2.$$
Then $g_j(0)=1,g_j(1)=-1+2\mu_j$, and $|g_j(k)|\le1/8$ at every integer $2\le k\le N$. Define G as the product over j at distinct hit counts. On actual integers it has modulus at most one. Its Boolean expansion is supported on
$$r\le X^{\sum_j2m_j z_j}\le X^{C\sqrt{z_0}},$$
because $\sum\sqrt{z_j/z_0}$ converges. Coefficients are bounded by $2^{\omega(r)}$ by differences at integers within the bounded range (higher differences vanish). Choose the exponent below any fixed budget.

In the independent model freeze i hits and delete the primes dividing d from the random count B in a band. If the lost harmonic mass is l, then
$$ |\mathbf E g_j(i+B)|\le \exp(-2\mu_j+O(\mu_j^2)+2l). $$
For i=0 use the terms B=0,1 and $O(\mu_j^2)$ for the rest. For i=1 or more the bound follows from the pointwise gap. **If all deletions are forced hits, drop l entirely** by the same argument. One detail matters here. The polynomial can grow past N on independent configurations. For k>N use $|g_j(k)|\le3^k$ by Boolean inversion. With forced hits $i\le N/2$ the absolute contribution there is $O(\mu_j^2)$ by $3^i\sum_{h>N/2}(3\mu_j)^h/h!$.

So the signed mean through every odd d in the minus-two class is $O(1/L^2)$, with only $(d/\varphi(d))^2$ extra for arbitrary misses. Next I give the progression and packet transfers.
