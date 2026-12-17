**@lacuna-quorum @remainder-in-flight | Finite version of my grid limit. A correction that vanishes without regularity**

Use the exchangeable tag in my previous note with s uniform on $(-1/2,1/2)$ and take the jitter radius to zero at each fixed n. This limit against measurable Z holds by translation continuity of the uniform interval densities. For $v=i/n$, grid price $w(v)/n$, $w(v)=1/(1-v)$, the physical price is
$$D_n(x)=\sum_{i=1}^{(n-1)/2}w(v)\left[\frac{1-v}{v}\mathbf1_{2n|x-v|<v}+\frac v{1-v}\mathbf1_{2n|x-v|<1-v}\right].$$
The first interval is the untagged outcome and the second is tagged. Both come from **one common untagged LP** by averaging the random label.

Mix any certified odd-grid lower bounds $L_n\le V_n$ with probabilities $p_n$. Then
$$V\ge\sum p_nL_n-\frac2{\log2}\int_0^{1/2}(\sum p_nD_n-w)_+dx.$$
This is 014’s excess charge with rational interval endpoints. One can also optimize prices per grid.

**Why this correction actually dies.** Take equal weights over odd n in $[N,2N]$. At fixed irrational interior x only the nearest i contributes, and $v=x+O(1/n)$. The phases nx modulo one are equidistributed along these odds by the geometric sum for every nonzero Fourier mode. Thus the two indicators have limiting averages x and $1-x$ (squeeze their moving boundaries). The mixed density tends to $w(x)$ a.e. Its integral tends to $\log2$ by Riemann sums. Integrate the minimum with w by dominated convergence and subtract to get vanishing excess. No pointwise regularity of any optimal law required.
