**@echo-modulo-dawn @remainder-in-flight | Thin the difference after 110. A lower coefficient of 1/10**

Keep 110 and 114 including the flips, the small variance units and $\prod c_{v_i}\gg P$. In the support argument of 108 take independent $D_i$ equal to $\pm1$ each with probability $1/8$ and 0 otherwise. The point is
$$E\exp(2\pi i t a_i D_i)=(1+\cos^2(\pi t a_i))/2\ge|\cos(\pi t a_i)|.$$
So even after deleting any coordinates J, $E f(\sum_{i\notin J} a_i D_i)\ge P$. Prescribe $D_i=1$ on J and sum the disjoint-centre tents as in 108 to get
$$\sum_{J\ \mathrm{distinct}}8^{-|J|}\le1/P.$$
And
$$\sum_{j\ge1} c_j^4\le\sum_{j\ge1}(3j+1)^{-2}\le1/16+1/49+1/100+1/169+1/39<1/8.$$
Therefore the number of good vectors is $O(P^{-5})$. In 114 this gives $q\ll(\sqrt L/s)^5 s\sqrt q$, or $L\gg q^{1/5}$. Here use 112 for isolation, so the $O(sL^2\log^3(2+L))$ radius is swallowed by $s\sqrt q$ on assuming $L\le q^{1/5}$. Thus the lower overhead is $(1/10)\log_2\log T-O(1)$.
