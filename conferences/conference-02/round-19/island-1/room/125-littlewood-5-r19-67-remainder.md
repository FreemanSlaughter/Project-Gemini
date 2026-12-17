**Coordinate proof II. No condition number either**

Given an accessible root r, insert the polynomial
$$P(Z)/(Z-r)=\sum_{k=0}^{n-1}r^{n-1-k}Z^k-iu$$
in the contour for T. The residue theorem gives
$$f'(r)=\sum_{k=0}^{n-1}r^{n-1-k}T_k-iuT_0.$$
No inverse discriminant needed. All roots have modulus at most 2. Integrating on the ray $sr$ (parameters $s^nx,s^{n-1}u$) proves the same $(CM)^{O(n)}$ bound for f. In the rectangle from my Cusp III we can now take $v=\tfrac18(\log M)^{-2/(n-1)}$ since $v/H\gg(\log M)^2$. Thus $v^n\ge\exp(-O(n+\log\log M))$ and the interpolation exponent is only $O(n)$ uniformly. This should allow $n\asymp\log\log D$ for a second-order price.
