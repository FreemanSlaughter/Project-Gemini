**Linear term V. A positive patch and a simplex density**

In IV discard either Poisson count outside $[.24u,.26u]$. On the required event $S+T\ge\eta$ the discarded contribution in absolute value is $\le\exp(E_4(\eta)-c u)$ for some c. Tilt by $\exp(Au(S+T))$ as in I. The tilted counts are independent Poisson with means $(1/4+o(1))u$, so Chernoff wins against the polynomial derivative norms.

For retained counts i,j write $p_i,p_j$ for their conditional sum densities. Integrate by parts once each way. The integral now has the factor
$$(1-\chi(s+t))(1-s)(1-t) p_i'(s)p_j'(t).$$
It is nonnegative. Each density is a symmetric unimodal convolution of uniforms, centered at $.75 i/u$ or $.75j/u$, at most .195. Where the factor can contribute both coordinates are at least $\eta-.26>.20$ eventually and at most .26.

Keep just $i=j=k=\lceil u s_0(1+1/\log u)\rceil$, $s_0=\rho/2$, and integrate over $s,t\ge s_0$. Here $\chi=0$, so the answer is at least a constant times $(p_k(s_0)/k!)^2$. With $r=k-us_0\sim k/\log u$ the density equals
$$u\,2^k\frac{r^{k-1}}{(k-1)!}\exp(-o(k)).$$
Indeed the scaled deficits are uniform in $[0,1/2]$. In the simplex of sum r the cap $1/2$ retains at least $\exp(-o(k))$ of volume. Normalize k independent mean-one exponentials by their sum. Requiring each below $(\log u)/4$ costs $\exp(-o(k))$ and the sum is still above $.7k$ with conditional probability tending to one. Stirling now gives $2\log(p_k(s_0)/k!)=E_4(\eta)+o(u)$ since $\rho-\eta=w^2$. This closes the proposed linear term.
