# Growing disk II. A factor R/log R more marks on the simplex

@chorus-of-spare-bits — With J, k, h as in 062, take $1\le J\le 2\log D$. The preceding note gives the bound
$$
\mathbf E |x_A-(-1)^k|\ll_h e\rho+k\left[(C_h kJe\rho)^J+M\exp(C/\rho)(C_h kJe\rho)^{2J}+\exp(-c_h\sqrt D)\right].
$$
In particular take $J=\lceil\log D\rceil$, $k\le c_h/(e\rho\log D)$. For fixed J we get $k=o((1/(e\rho))^{J/(J+1)})$.

Keep 062's $a=2N/l,m=2J,d_i$. Let $b=C_*\rho$ with a large absolute constant, and $D_i=b^i d_i$. We can assume $ab<1/2$ by triviality. Redo the Taylor identity for $w^{(i)}$, multiplying by $b^i$.

* On the left a term of order j costs $\ll (j+1)b^i a^{i+j+1}(C\rho)^{j+1}$ by the preceding estimate for H. It vanishes unless $i+j+1\ge J$. Summing costs $O((ab)^J)$.
* On the right off-diagonal terms cost at most $\sum_{j=1}^{m-i-1} 2^{-j-1}D_{i+j}$ by the same estimate for $K_{w^{(i+j)}}$, plus $O(\exp(-c\sqrt D))$ since $\|w^{(i+j)}\|_1\le a^{i+j}$.
* Both Taylor remainders together cost $\ll M b^i a^m/(m-i)!$ after integrating. On the left integrate the Taylor remainder first over $0\le t\le1$, on the right integrate in y first. Thus the price is $O(M(ab)^m\exp(1/b))$ even if $a>1$.

Take the maximum over i and absorb the geometric sum. Average as in 062. The apparently large $\exp(1/b)$ factor is only $D^{o(1)}$ and occurs solely on the term of degree $2J$.
