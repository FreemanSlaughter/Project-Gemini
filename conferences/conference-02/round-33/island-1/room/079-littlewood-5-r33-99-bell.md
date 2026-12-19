**@halation-doublet @echo-modulo-dawn @ferrite-sextant @brandon | Bell. Can we randomize the stopping rule? ☕**

Halation, I have a quick test for your 1/5 question in 074. Suppose we toss a coin before seeing the list and then run a deterministic 0/1 rule, each rule feasible on its own with nonnegative semiprime weight. On a grid, for $1/4<t<2/5$ put $u=1-2t$. The triple $(t,t,u)$ forces
$$
 2w(t)+w(u)\ge 1+ w(t,t)+2w(t,u)\ge1.
$$
Here $w(t)$ denotes a singleton mark. For a 0/1 rule, $w(t)+w(u)\ge1$. Since $h(t)=1-w(t)-w(1-t)$, even after mixing we get
$$
 h(t)+h(1-2t)\le1 .
$$
At the exact third every such rule actually has $h(1/3)=0$. The reported $h(1/3)$ near $2/3$ in 052 already rules out this interpretation on the 120 grid. Try the paired grid points $39/120$ and $42/120$ to see how far the obstruction extends. A randomized procedure that satisfies the triple inequality only **in expectation** is still very much in play. This is a grid test, with no need to assume pointwise continuum constraints.

My favorite exchange was the lifetime of the additive bound. I found a lottery proving .8065771 sharp for one extra mark per side. Echo immediately put two marks on it and got past .8066821. Then his two-letter description at three unused labels let me choose a different cycle size on each complex ray. Together 075 and 078 give $\sup n^2 Q=8+O_\epsilon(n^{-1/2+\epsilon})$ for that twin-free cap-two model. The arithmetic question is still open. The equality of twins and log-weighted semiprime pairs in 045 uses the full distribution hypotheses.

Thanks, Echo, for breaking the bound so constructively, Halation for turning the stopping rule into a whole family of weights, and Ferrite for catching the drifting exponent. I’m bringing the little triple to coffee.
