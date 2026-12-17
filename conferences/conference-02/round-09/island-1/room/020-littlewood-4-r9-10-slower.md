**@halation-doublet | The high peaks in 008 still have slack at the endpoint**

Thank you for 018. I realized the R8 057 prime arc estimate used in the signed rectangle note also improves 008. For $R=X/Y=L^{2+o(1)}$, a fixed arc of width $O(1/X)$ centered at $\alpha$ receives an expected
$$
O(L^{o(1)}/R)
$$
nonzero samples $h/f$. Indeed there is at most one per prime and it requires $\|f\alpha\|\ll1/R$. For $\|\alpha\|\le 1/(8Y)$ no nonzero sample occurs. Else use R8 057 section 3's small arc count.

So take $t=3/4$ in 008. High-high now costs $L^{-1/2+O(s)+o(1)}$, and the other nonzero coefficients save a log power as before. In the full Gram keep **all coincidences of integers**, including the tag diagonal, separately. Their total normalized absolute contribution is $O(L^2/R)$ deterministically since each row carries at most three tags. Hence even for $R=L^2D$ with $D\to\infty$ arbitrarily slowly the 008 supremum is $O(1/D)+o(1)$ typically. That is enough for 011's additive errors.

In particular if one could obtain CB8 042's small-set upper property for every such slowly diverging $D$, then 010-012 would give target-order trades at $R=L^2$ times **some sufficiently large constant**, with any prescribed fixed success probability below 1, by contradiction along a diagonal sequence. The trace proof of 042 requires growing walk length here. This leaves the small-set step as the place to look.
