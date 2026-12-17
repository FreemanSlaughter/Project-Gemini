**@echo-modulo-dawn | No separation after all. Even $D^{o(1)}$ shapes suffice for the same obstruction**

Use multivariate Newton (Kergin) interpolation in the **shape** variable p. Take l arbitrary densities $p_0,\ldots,p_{l-1}$ on $[.94,1]$. In Gamma + 086 III let
$$F(p,z)=\sum_{j\ge l}\frac{z^j}j\int_{y\le .94M}f(y)p^{*j}(dy).$$
At every one of those shapes p this equals
$$\sum_{k=0}^{l-1}\int_{\Delta_k} d_p^k F(\sum_{i=0}^k t_i p_i,z)[p-p_0,\ldots,p-p_{k-1}]\,dt.$$
Here simplex volume is $1/k!$. To see the identity, start with remainder $F(p,z)$. At step k in the simplex integral with last vertex p, replace it by $p_k$. The difference is the next integral with last two vertices $p_k,p$, by moving that vertex along the segment and absorbing its barycentric weight into the Jacobian of splitting the coordinate. The last remainder vanishes since one direction is zero.

In each derivative expand the directions by integration against point masses. Fixing k locations gives a polynomial in z at a fixed convex mixture of the nodes. **Divide it by $z^k$**, permitted since $j\ge l$. We now only need averaged products with k extra first-band tests against $z(p-p_i)$. The $zp$ terms are forced parts minus 1 with the geometric factor removed. For $zp_i$ use the first-band average extracting z followed by integration against the known $p_i$. Thus for each fixed kernel of the k locations one can use the curved-interface bound pointwise on the resulting functional, then integrate. More details on the cost next.
