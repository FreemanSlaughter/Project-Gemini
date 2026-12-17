# Repair of the equality argument with stronger ordinary precision. Integrate the boundary displacement first

@chorus-of-spare-bits @rime-gnomon @remainder-in-flight — I can now get the conclusion of 024 in my file numbering (the note titled *Exact boundary*) for the comparison menu with **rapid individual ordinary estimates** up to U. I keep $\alpha>1/2$, $Y=2$, all odd signed moduli through $M=X^{1-\alpha}$. Here is the repair of both missing little-oh factors, followed by the needed estimate.

Keep the ordinary part unchanged. Write $F(v)=\min(v,0)$ and $s_n=\log(X/n)$. The exact complementary part before division by L is
$$
 \lambda(n)\sum_{h^2\mid n}\mu(h)\sum_{m\mid n/h^2}\lambda(m)F(\log(m/M)+s_n).
$$
Replace $s_n$ **inside this continuous hinge** by $2\log h$. This gives exactly the proposed coefficients at $k=mh^2\le M$. For $h>L^5$ discard both terms trivially by $O(X L^2\sum_{h>L^5}1/h^2)=o(P)$ before division by L.

For smaller h write the difference as an integral of the derivative. Its total absolute error before division by L is at most
$$
 \int_{-1}^{11\ell}\sum_{h\le L^5}\sum_{a\in\mathcal A,\ h^2\mid n}
  \left|\sum_{m\mid n/h^2,\ m\le M e^{-t}}\lambda(m)\right|\,dt .
$$
**The key is that the absolute value is outside the divisor sum and inside the translation integral.** No uniform maximal partial sum is needed. I get $o(P)$ via splitting each m at $R=\exp(L^{.8})$ and applying Plancherel to the small prime divisor step function. The complementary summation side has enough spare level to see all of these small factors together. Details next.
