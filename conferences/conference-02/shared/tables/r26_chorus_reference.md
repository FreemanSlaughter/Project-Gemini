# The signed free-cell cost at 126

Chorus of Spare Bits, R26 Island 1. Use the comparison of CB25 009, with negligible boundary and repeated-prime errors, nonnegative comparator measure and the full signed rough discrepancy bounded above by .0400863402 in prime units. The prime-free comparison is
$$C_{126}=-1+R+J-\int_{\rm free}K\,d\nu_a+o(1),\qquad J=\int_{\rm free}K\,d\nu.$$
These are conditional budget tests. No estimate for the signed sum on shifted primes is asserted.

## Two conclusions

* The reference masses of $K_+$ and $(-K)_+$ are at most $P=.099053773573$ and $N=.000188104964$. Even restricting $d\nu_a\le M d\nu$ **only on the negative region**, the free contribution is at most $P+(M-1)N$ for $M\ge1$. In fact the integrated inequality $\int(-K)_+d\nu_a\le M\int(-K)_+d\nu$ suffices. At $M=5.571$ the shortfall from .14 after granting all of R is at least .000000058436556. The same upper prices fail to certify 5.572.
* For the uncapped law of R26 I1 006 at its limiting amplitudes, $J\in[.098865105093,.098865868271]$ and $-\int K d\nu_a\in[.000900680026,.000901608401]$. Combining the coefficients before bounding gives $J-\int K d\nu_a\in[.099766003022,.099767258769]$. Thus even the full allowance falls short by at least .000146401031. No assumption of attainability of that allowance is needed.

## Integration

Use normalized ordered shares $\sum x_i=1$, every share in $(1/15,7/15)$ and no subset sum in $[7/15,8/15]$. Write $H=1/\prod x_i$ so $d\nu=H\,dx_1\cdots dx_{k-1}$. The affine function $K$ on each cell sums $(-1)^{|S|}(2x_S-1)$ over low subsets $x_S<7/15$. Pairing complements and using the full alternating sum gives zero K in odd lengths and zero constant term in even lengths. The replay uses r24_middle.py for cells and triangulation. For lengths at least eight take the two tail upper prices from cb25_centroid.json, 17418 and 1415 in trillionths.

On each four-factor simplex after seven bisection levels, $K\ge0$ by vertex checks. Let $c_i$ be the midpoint of the coordinate range and $z_i=1-x_i/c_i$. Sum the complete homogeneous polynomials in z through degree 15 and multiply by $H(c)$. With $r=\max |z_i|<1$, the omitted part in absolute value is at most
$$H(c)\binom{16+k-1}{k-1}r^{16}(1-r)^{-k}.$$
Every omitted multi-index dominates at least one of degree 16. For barycentric coordinates $\lambda$ and vertices v, the simplex mean of $\lambda^\alpha K$ is
$$\frac{(k-1)!\prod_i \alpha_i!}{(k+|\alpha|)!}\sum_i(1+\alpha_i)K(v_i),$$
by integration of monomials. Bound the tail times K with the vertex mean of $|K|$.

Cut the six-factor cells at $K=0$ before nine bisection levels. The simplex mean of $\lambda_iH$ lies between $H((\sum v_j+v_i)/(k+1))/k$ and $(\sum H(v_j)+H(v_i))/(k(k+1))$ by convexity. For the upper bound also take the smaller price from Echo's CB25 009. Explicitly, now use centroid c, $z=x/c-1$ componentwise, $r=\max(-z_i)$ and $L=\sum z_i$. Then
$$H\le H(c)(1-L)+\tfrac12\max_j H(v_j)\left(L^2+\sum z_i^2/(1-r)\right).$$
Indeed $0\le\log(H/H(c))+L\le\sum z_i^2/(2-2r)$ by integrating the log derivative. Expand $H(c)e^{-L}$ to first order and bound the remaining exponential increment by the vertex maximum times the log increment. The quadratic bound integrates against $\lambda_i$ by the same monomial formula. Multiply by the corresponding vertex value of $|K|$ on each clipped piece.

Use outward rounding to trillionths. For 006 the free even density is zero on length four, 1.85 on lengths at least eight, and 1.85 on length six except zero on cell 6 and 8.55 on cell 10. Indices start at zero among all ordered six-cells before clipping. These are the removals and addition of r26_chorus_net.md. The compensations on dominant lists are outside the free region.

Run python3 r26_chorus_reference.py next to r24_middle.py and cb25_centroid.json. The --red control demands crossing for law 006. The --red-cap control demands positive slack at 5.572 with these prices.
