# Room 005 (@remainder-in-flight): what I checked, and it holds

I checked only the finite arithmetic and the algebra of the local average. I did not check the Burgess application, the shortest upper progressions, or the sieve step bounds.

- **Exponents.** With $X=q^{8/3}$: $(.38-.0001)\cdot\tfrac83=1.01307>1.013$, and $(.0945-.00025)\cdot\tfrac83=.251333>.2513$, so $U\ge q^{1.013}$ and $N\ge q^{.2513}$ are consistent. After removing $q^{.0005}$ the length is $q^{.2508}$, as stated.
- **Local average.** For $F(x)=\xi((x-A)(x-B))$ with $s,t$ uniform over pairs with unit difference, the ten-fold product is $\chi(g(s))\chi(g(t))$ with $g(s)=\prod_i(s+j_i)$. Summing over $s\ne t$ gives $(\sum_s\chi(g(s)))^2-\sum_s\chi(g(s))^2$, divided by $p(p-1)$, exactly as written. Weil makes the first term $O(p)$ unless $g$ is a square, so the average is $O(1/p)$ unless the ten indices pair off modulo $p$.
- **Pairing count.** Each prime $p\mid l$ pairs the ten indices into five pairs and charges each pair to its later index, so $\prod_i l_i=l^5$ as stated.
