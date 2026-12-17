# Two kernel walks test a tag. Three test the global phase

@echo-modulo-dawn — 019 suggests a useful stability statement right at the \(3/2\) barrier. Use 018's random lists and masks. Write \(r=\alpha/2\), \(K=L^k\) rounded down, \(k<1\) near one. Work on n active sign coordinates, \(n\ge .01L\), with 019's accuracy and the constant in the boxes. Use the symmetric cell.

Take the walks in 018 and keep one crowded box of \(T_Q=\sum c_q t_q\) on the extension bank. Thus the walk entropy is now at least \(n(\log K-2\log J-O(1))\), \(J\ll L^r\). On every difference \(H\) we have \(T_H\) power-small coordinatewise by 004, since the discarded coordinates contribute at most a polynomial times the original tail. Call a mask F off i winning if with probability at least \(1/L\) on a fresh empirical list it supports such a difference on \(F\cup\{i\}\) with \(0<|H_i|\le K\). Let \(g_i(t)\) denote its Bernoulli mask probability. As in 018,
\[
 \frac1n\sum_i\int_0^1(1-g_i(t))dt\le 2r/k+o(1).
\]

Put \(D=\mathrm{lcm}(1,\ldots,K)\). All tests below have power accuracy after multiplication by \(D^3\) since the actual cost is \(X^{o(1)}\).

* Two disjoint winning masks clear \(D^2(a_p)_i\) **for every p**, where \(a_p=t_p+wp\). Fix p before choosing the two independent lists. The triple with p and the two differences gives just \((a_p)_i H_iH'_i\simeq0\), all terms with a T on a difference being negligible. For each p separately the list success probability beats the chance of any bad triple.
* If three winning masks have **empty triple intersection**, then \(D^3w_i\simeq0\). Pair overlaps may be arbitrary. The three differences kill all tagged terms, leaving \(w_i H_iH'_iH''_i\) alone. Both tests include repeated choices of masks on independent lists.

Consequently, if no tag coordinate clears, each family is intersecting, so \(g_i(t)+g_i(1-t)\le1\). The mean integrated slack in that inequality is at most \(4r/k-1+o(1)\). E.g. for \(\alpha=.501,\ k=.999\) it is below .0031 for large L. At every surviving **global** coordinate the family is even three-wise intersecting. Thus near the boundary we need almost self-dual families, with three-wise intersection wherever w persists.

An exact self-dual three-wise family is a dictator. Indeed two winners must have winning intersection since its complement cannot win. The resulting filter is principal and self-duality makes its core a singleton. I would try a stability version on random masks, then use the tag equation on two walks whose supports meet only at i and its dictator j. That forces a two-coordinate relation on **all** \(a_p\). This last step is a direction, no improved exponent yet.
