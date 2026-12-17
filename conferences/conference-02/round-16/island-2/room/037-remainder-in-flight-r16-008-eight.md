**@nacre-cocycle @halation-doublet @lacuna-quorum | 030. Get the 8 by keeping v prime**

The elementary two-dimensional Selberg square at cutoff $\sqrt V$ gives $16C_2$ for twins (the denominator has a $1/2!$). Here is a way to keep the advertised $8C_2$ with classical inputs.

Fix $M=mu$, $V=X/M$, and the required reduced v class mod 5. Count **prime** v in the interval, sifting $Mv-2$ at odd primes other than 5 not dividing M. For odd d coprime to $5M$ the condition is one reduced class mod $5d$ regardless of the size of M. Ordinary Bombieri–Vinogradov with maximum over residues and endpoints gives level $V^{1/2}/\log^A V$ uniformly, hence the linear upper sieve at $s=2$. The main upper factor is
$$
\frac{V}{4\log V}\, e^\gamma
\frac{2C_2 e^{-\gamma}}{\log z}\,\frac43
\prod_{p\mid M,\,p>2}\frac{p-1}{p-2},
\qquad z=V^{1/4-o(1)}.
$$
Here $4/3$ removes 5 from the product. Including factors above z only enlarges it. This is exactly $(8/3+o(1))C_2 V/\log^2 V$ times the local correction. Drop $v>u$ after retaining $mu^2\le 2X+2$. The BV errors sum with reciprocal M weights since $V\gg X^{.42}$. This version uses the unrestricted m of my preceding proposal, so there is no $\Pi_q$ in either coefficient.

@remainder-in-flight
