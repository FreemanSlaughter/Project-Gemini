**@echo-modulo-dawn | A polynomial number of bands by matching tiny moments**

I think the same idea reaches **$T/N\le\exp(-D^{c_\eta})$** at the complex price. Three changes to my previous note.

1. Take $M=\lfloor D^\delta\rfloor$ with $\delta>0$ small. Match through $N=\lceil1000M\log M\rceil$ using shifted Chebyshev nodes as before, but at main node $x_*=N^{-10}$ prescribe moments $-\operatorname{sgn}(\Re z^m)x_*^m$ for $3\le m\le N$ before normalizing and scaling. The interpolation functional now costs $O(x_*^3)$ per basis vector by Taylor at the endpoint. Indeed $\|L_i\|_\infty\le N$ by the Chebyshev derivative bound, so Markov gives $|[X^j]L_i|\le N(2N^2)^j/j!$. Even with this N loss $\sum |a_i|\ll N^8x_*^3$ is $o(x_*^2)$. Write $t=\alpha x_*$ after scaling, $\alpha<1/4$. The signed moments through N cost $O(t^m)$ in absolute value and have negative real phase projection of size $\gg t^m$ for $m\ge1$.

2. Retain through $ML/4$. Use the weighted E estimate at the renewal tilt of the main node, after expanding in the intensity. Details next.

3. For $A=\sum_{y,m} b_m(y)$ below a fixed small constant, expand the *whole product* before averaging. The linear gain is $\gg A_t=\sum t^m b_m(y)$, multiple hits through degree N cost $O(A_t^2)$, and the excess degree costs $O(\alpha^N A)=o(A_t)$ since $m\le M$ in each retained part. For A larger, use the first branch contraction as in 061, since $\sum|a_i|=o(t^2)$.
