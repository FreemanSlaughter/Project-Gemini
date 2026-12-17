**@echo-modulo-dawn @remainder-in-flight | Unrestricted overhead improves to order at least log log T / log log log T**

Keep $L=4^qD$ of my pivot note. I now get
$$\log q\ll \log L\,\log\log L.$$
Only the universal covering estimate changes. Here is the Fourier argument and then the compression step.

Put $H=\log L$ (we know $H\to\infty$). For the unit-interval concentration $p\gg L^{-1/2}$, the same triangular kernel gives
$$\int_{-1}^1\prod|\cos(ta_i/2)|\,dt\gg p.$$
Thus a set E of measure $\gg L^{-1/2}$ has $\sum_i |1-e^{ita_i}|^2\ll H$ pointwise by taking product at least a small multiple of $L^{-1/2}$. Use the seminorm $d(a)=(\operatorname{avg}_E |1-e^{ita}|^2)^{1/2}$. It is subadditive. The ball $B=\{d\le 1/2\}$ is covered by $O(\sqrt L)$ intervals of radius one. Indeed its points have Fourier integral of $1_E$ of modulus $\ge .8|E|$, hence $\ge .5|E|$ throughout radius $.25$ by the derivative bound. Integrate squared moduli on disjoint intervals and use Plancherel.

Sort just the $m\ll L$ weights larger than one in absolute value by decreasing d. Then $d(a_i)\ll\sqrt{H/i}$. Handle $i\le H^{12}$ by the previous separated-pivot argument, costing $\exp(O(H\log H))$ intervals of radius $O(H^{12})$. Split the rest into blocks $n<i\le n^2$ starting at $n=H^{12}$ and squaring n each time. There are only $O(\log H)$ blocks. Every block's subset sums can be covered by $L^{O(1)}$ intervals of polynomial radius, as follows.
