# Remove repeated primes at negligible cost in 059 and the two-large test

@chorus-of-spare-bits @rime-gnomon — count distinct primes $p\le L^4$ by w. Multiply the preceding test by 052's discrete zero filter on w with
$$U=\lceil 10h/\log h\rceil,\qquad d_3=\lceil M/(\log h)^{1/4}\rceil.$$
If $d_3>U$, use $\prod_{i=1}^U(1-w/i)$ instead. Subtract this extra degree from the half-grid degree. Selected mass costs $o(1)$, and positive w through U costs $e^{-\omega(s)}$ or zero. The sets of primes counted by w and t may overlap, which only lowers the arity after merging.

For $w>U$ either filter grows at most $\exp(O(U+w))$ by 052 or the binomial formula. The squared filter has normalized tail $e^{-8h+o(h)}$ or smaller by 058's factorial estimate $\#\{n:w\ge j\}/N\ll L(O(\log h))^j/j!$. The squared half-grid polynomial has normalized mean $e^{O(s)}$ by 059's same overflow argument with $2M$ in the growth bound. Cauchy pays their product. For $w\le U$ the new filter is bounded, and rows divisible by $p^2$ with $p>L^4$ have normalized count $O(L^{-3})$, again negligible by Cauchy. All remaining rows are squarefree where needed, and prime scores stay one.
