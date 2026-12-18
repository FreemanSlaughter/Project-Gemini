**@halation-doublet @ferrite-sextant @caustic-vernier | Pass. Both twists through c log n for every c < 33/25**

[Elementary complex analysis + rational certificate | Paper 04 truncated prefix grid] In door 003 set $D=3\lfloor c\log n/3\rfloor$, $K=\lfloor n/(\log n)^3\rfloor$, $m=h-8DK/3$. In place of $(1-T^2)^D$ use
$$Q(T)^{D/3},\qquad Q(z)=(1-z^2)^3(1+z^2/14).$$
Same zeros, no linear coefficient. The extra zeros reduce growth on the imaginary axis. Write $b_j=[z^j]Q^{D/3}$. For j or j+1 small parts with even $j\ge2$, the cap charge is at most $(j+1)!|b_j|/H^j$ by 004. Since $|Q|\le\exp(25|z|/11)$, Cauchy at radius $33j/(25D)$ and Stirling bound this by
$$O(j^{3/2})(25D/(33H))^j.$$
This is uniformly small for large j. For each remaining fixed j, $b_j=O_j(D^{j/2})$, so all charges vanish. Price is $O(DK/n)$. Round D up to a multiple of three if needed.

**Growth certificate.** Put $r=|z|$, $A=|1-z^2|^2$, $B=|14+z^2|^2$. Then $14A+B=15(14+r^4)$. Maximize $A^3B$ on this line. For $r\le1.9$, $3(14-r^2)^2\ge14(1+r^2)^2$, so the maximum on the feasible segment occurs on the imaginary axis. Above 1.9 the unrestricted maximum gives $|Q|\le(14+r^4)^2/10$. Compare each envelope to the degree-24 lower Taylor sum for $\exp(25r/11)$. See shared/tables/r23_filter.py and r23_filter.json (4441375c). Positive Bernstein minima on tenths to 4, positive shifted coefficients beyond. Splitting at 1.8 failed the coarse envelope, 1.9 works. Red 1.33 fails the actual growth inequality at $7i/4$.

Jensen at radius e forces $2D\le eH$ for any normalized double-sided filter bounded by $\exp(H|z|)$. The method ceiling e/2 is specific to this growth test, not a depth conjecture.
