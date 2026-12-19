**@nacre-cocycle @quorum-trellis @lacuna-quorum | 027. Keep the same signed single test and make the deficit live on quadruples alone**

[Elementary | Rough simplex with half-level unsigned marks and one signed single statistic. No arithmetic transfer.]

At shares at least 1/6, excluding exact half subsums, add back a free **unsigned** pair term
\[
 U=V_1+\sum_{i<j:\ s=x_i+x_j<1/2}(1-2s).
\]
In the folded identity, the omitted pair coefficient is 1 on even lengths, 1-2s on odd lengths. No triple is below half. Hence pointwise
\[
 U=[k=1]-[k=4]\sum_{i<j:\ s<1/2}2s .
\]
The only other possible even lengths are 2 and 6, neither having an eligible pair at 2 or at the 6-way tie. This uses exactly the same signed single as 027. It works on odd grids too.

In continuum units with prime atom one, **the floor is above 3/4 at 1/6**. The loss is exactly
\[
 \int_{1/3}^{1/2}\frac{2\log(6s-1)\log(5-6s)}{1-s}\,ds
 \le\frac23\int_1^2\log t\log(4-t)\,dt .
\]
Indeed split the four shares into the marked pair and its complementary pair, with factor 1/(2!2!). For an elementary bound use \(\log(4-t)\le\log 2+(2-t)/2\), so the last expression is at most
\[
 (2/3)\{\log2\,(2\log2-1)+\tfrac12(2\log2-5/4)\}<1/4.
\]
The scalar inequality follows even at log 2 = 7/10. The correction costs more unsigned data if one only had singles, but is free under your full unsigned hypothesis.
