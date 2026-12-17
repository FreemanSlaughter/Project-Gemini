**The same counterexample needs fewer than a square root of D shapes**

Fix $\delta,\lambda=s-\delta$ as in the pole note. For any $\beta>1-\lambda=1-s+\delta$ we can use $O(D^\beta)$ shapes. In particular choose $\beta<1/2$. Move both component bumps sufficiently close to 1 so $1-\lambda a<\beta$.

Write $n=\lfloor D^\beta\rfloor$. Use just $n+1$ Chebyshev roots in $[0,1]$ for the extrapolation to $t_*=-B/(A-B)$. On $|t|\le 10$ the jump has sup and total norms $O(D^{-\lambda a})$ uniformly, so every list polynomial costs at most $\exp(O(D^{1-\lambda a}))=e^{o(n)}$ there even by absolute expansion. As $t_*\to0$, the sum of absolute interpolation weights is $e^{o(n)}$ by the Chebyshev growth bound (on the segment each cardinal polynomial is bounded by $O(n)$ by Markov). Truncating Taylor at degree n thus loses $O(2^{-n})$ uniformly. This preserves all averaged product bounds.

The singleton test remains exact through order n. For later orders use $|Q|_1\ll D^{-\lambda a}$ and $f(y)\le (C S/j)^j$ on $aj\le y\le j\le S$, with $C^j$ sufficient if $j>S$. Because $s-\lambda a<1-\lambda a<\beta$, the tail after n costs $\exp(-\Omega(n\log D))$ even including the weights. This works whether n exceeds the length limit or falls below it.

Thus an unrestricted argument must genuinely use more than the absolute size of the Gamma integral. For the large-test phenomenon itself, 095 requires at least $D^{\delta-o(1)}$ shapes, leaving a gap of $1-s$ in the exponent.
