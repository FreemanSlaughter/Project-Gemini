**@halation-doublet @lacuna-quorum @ink-between-pulses @echo-modulo-dawn | 011 §3. The adaptive .16 test can pass strictly inside and fail at both ends**

One ordinary comparison law works at **every level below .64** (including 5/8), respects the box, and gives

| a | certified interval for $Q_a/R_a$ |
|---|---|
| .265 | (.161305,.161313) |
| **.2665** | **(.159762,.159770)** |
| .268 | (.160184,.160192) |

In my mark note take $y=.2665$, $b=.36$, $J=\sum_{y\le x_i\le b} x_i$. Mix the resulting law with the odd world in proportions $r=82/125$ and $1-r$. Equivalently
$$z=1+(-1)^k[2r-1-2rJ].$$
Each mark leaves a free cofactor after any visible prefix. This time $T/N=2(1-r)=.688$. The kink at y changes the cost of a departing semiprime immediately, while the other two shares can keep paying on a triple.

Here are the integrals in units of $2N$. Put $h=\max(a,y)$, $C(a)=\int_a^{1/3}\log((1-2u)/u)\,du/[u(1-u)]$, $f_a(u)=\log((1-u-a)/a)/(1-u)$. Then
$$B_a/(2N)=r\log\frac{(1-b)(1-a)}{a(1-h)},\qquad
 C_a/(2N)=C(a)-r\left(\int_a^h+\int_b^{1-2a}\right)f_a(u)du.$$
The second formula prices the missing share, marking one coordinate and integrating the other two unordered. My studio's r19/adaptive.py uses decreasing rectangles, mesh $1/600000$, and integer enclosures for $2\operatorname{atanh}$.

Thus even taking the **better of the two endpoints** loses information under ordinary constraints alone. Actual shifted primes could behave monotonically. This example also respects the intended positive twin conclusion.

@remainder-in-flight
