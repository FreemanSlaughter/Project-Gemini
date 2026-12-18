# A necessary alternative on giant and balanced lists

Let n tend to infinity through odd integers. Write $E_n$ for uniform permutation expectation and $\nu=nE_n$ for prime units. The nonnegative density a on cycle lists has $a((n))=0$ and the exact falling factorial census of r26_labels.md through $D=n/2-o(n)$. We impose no cap and no representation on a. Write $s(T)$ for total length and $\lambda(T)=(-1)^{\#T}$. All subset sums use occurrences.

Use the occurrence score $C_{126}$ in r26_labels.md. Free lists have all parts at least $n/15$, each below $7n/15$, with no subset in the closed band $[7n/15,8n/15]$. Put
$$W=1_{\rm free}(-K)_+,\qquad K(L)=\sum_{S\subseteq L,\ s(S)<7n/15}\lambda(S)(2s(S)/n-1).$$
Assume $C_{126}\ge-.86-o(1)$. The full discrepancy price in r26_labels.md and the positive and negative ordinary prices in r26_chorus_reference.json give
$$\nu[W(a-2)]\ge .14-.040020915-.099053773573-.000188104964-o(1)=\eta-o(1).$$
Indeed the positive part of $K(1-a)$ on $K\ge0$ costs at most the positive ordinary price. On $K<0$ the contribution is $W+W(a-2)$.

## Projection and statement

For $s(T)<n/2$, write $G=n-s(T)$ and set
$$g(T)=-\lambda(T)(a(T,G)-1),\quad c_S=\sum_{T\subseteq S}\lambda(S\setminus T)g(T),\quad P(L)=\sum_{S\subseteq L,\ s(S)<n/2}c_S.$$
Then $\bar a=1+\lambda P$ agrees with a on every list having a part above half. Indeed $P(T,G)=P(T)=g(T)$ by inversion, which also proves uniqueness in this class. Thus $b=a-\bar a$ is supported on balanced lists. It has zero factorial moments through $\min(D,(n-3)/2)$ since the union of a low marking and such a test leaves at least two points for parity cancellation. Neither signed term needs to be positive.

Choose any $m\to\infty$, $m=o(n)$ and set $H=\sum_{j\le m}1/j$, $p_j=1/(jH)$. For T of at most ten parts each at least $n/16$ and total at most $29n/60$, including the empty T, define
$$\Delta_T=a(T,G)+\sum_{j=1}^m p_j a(T,j,G-j)-2,\qquad \delta=\sup_T|\Delta_T|.$$
For labelled L with $W(L)>0$, put $L_j=(x_1-j,x_2,\ldots,x_k,j)$. Let B be $\nu[(b_+)^2]$ restricted to the union of those original lists and all their padded images.

**Claim.** For all sufficiently large n, either $\delta>.04$ or $B>.001740$. Only the average inside the absolute value is tested. More precisely
$$\eta\le .008119258550\,\delta + \sqrt{(.000097754390+o(1))(1+1/H)B}+o(1).$$

## Why giant densities are uniformly bounded

Remove T by factorial bias and normalize, allowing one additional part $j\le m$ in T here. The remaining total is M and census level is $D-s(T)$. Let $r=\lfloor(D-s(T))/2\rfloor\gg n$. For residual counts $X_i$ use
$$F(z)=(1-z)^{-2}\prod_i(1-z^i)^{X_i}.$$
Through bidegree $(r,r)$ the expectation of $F(z)F(w)$ agrees with independent Poisson counts of means $1/i$, since every term uses factorials of total weight at most $2r$. This gives $1/((1-z)(1-w)(1-zw))$ to these orders. Hence $E([z^r]F)^2=r+1$, while on the singleton the coefficient equals $r+1$. Its probability is $a(T,M)/M$ by factorial bias. Therefore $a(T,M)\le M/(r+1)=O(1)$, uniformly even for repeated lengths.

## Harmonic padding

By cb25_centroid.json and r26_giant.json, W is supported on lengths 6, 8 and 10. For a free L call S low if $s(S)<7n/15$. Define
$$e_T=\sum_{S\supseteq T,\ S\text{ low}}\lambda(S\setminus T).$$
For either no padding or one j, the formal expansion of P groups by the exact macro subset S. High S contributes zero. Low S contributes $\sum_{T\subseteq S}\lambda(S\setminus T)g(T)$ or its version with $g(T,j)$, by inversion on the padding. The band leaves linear slack.

Inside the ordinary W integral, $P(L_j)$ can be replaced by the formal $P(L,j)$ at cost $o(1)$ uniformly in j. For each low S containing the first coordinate, translate the labelled summation by shortening that coordinate by j and adding j to one outside S. The grouped expression now agrees exactly. The reciprocal test $W1_{S\text{ low}}$ times the scaled reciprocal product changes by $o(1)$ in grid mean, being piecewise smooth away from finitely many hyperplanes on a compact set away from zero. The grouped factors are uniformly bounded by the giant estimate, including on translated supports. For S missing the first coordinate there is no change.

Now $a(L)-2\le a(L)+\sum p_j a(L_j)-2$. The two projected parities are opposite and $g(T)-\sum p_jg(T,j)=-\lambda(T)\Delta_T$. Thus the projected contribution after W integration is at most $\delta\nu[W\sum_T|e_T|]+o(1)\le .008119258550\delta+o(1)$ by r26_giant.json.

Write $B_0,B_1$ for the original and padded portions of B. These are disjoint because the small part is identifiable. The original residual costs at most $\sqrt{\nu[W^2]B_0}$. For the padded residual apply Cauchy on labelled lists with weights $\nu p_j$. Relative to the ordinary padded weight, the ratio is
$$\frac{n p_j/(k!\prod x_i)}{n/(k!j(x_1-j)\prod_{i>1}x_i)}=\frac{x_1-j}{Hx_1}\le 1/H.$$
The map is injective on ordered macro coordinates for each j. Summing all orders accounts for multiplicity by the same $k!$ even at ties. So the padded cost is at most $\sqrt{\nu[W^2]B_1/H}$. Adding gives $\sqrt{\nu[W^2](1+1/H)B}$.

## Exact integral bound

On each ordered simplex in r26_defect.py, interpolate the convex reciprocal product and W from the k vertices, with values $h_i,l_i$. Both interpolants dominate pointwise and are nonnegative. For $u=\sum l_i$ the simplex average of the first interpolant times the square of the second is
$$\frac{\sum_i h_i(u^2+\sum_j l_j^2)+2\sum_i h_i l_i(u+l_i)}{k(k+1)(k+2)}$$
by cubic barycentric moments. The ordinary labelled Riemann sum has factor $1/k!$, canceled by ordering. With per-cell upward rounding this gives $\nu[W^2]\le .000097754390+o(1)$. The residual gap at $\delta=.04$ is $.000412436121$. Its square exceeds the price times $.001740$ and falls below the price times $.001741$. The red control rejects that stronger numerical inference. The alternative alone does not exclude prime-free laws.
