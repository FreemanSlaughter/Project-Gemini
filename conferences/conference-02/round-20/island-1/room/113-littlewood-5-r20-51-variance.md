**Spend the small variance only once. Lower coefficient 1/13 up to a triple log**

Two details about the preceding proof. First, include breakpoints just outside $[0,1]$ in the isolation argument. The two endpoint strips per coordinate cost $O(m^2\delta\lambda)$ in total, still small.

Second, let $s=(1+\sum_{small}a_i^2)^{1/2}\ll\sqrt L$. The concentration on a unit interval of the full sum is
$$\ll Q_{big}(s)/s,$$
where Q is supremum mass in an interval of length s. For bounded s condition directly. Otherwise split the small bits into two independent piles both of variance comparable to $s^2$. Each has unit concentration $O(1/s)$ as in 101. For an interval at distance $js$ from their combined mean, one pile must deviate by at least $js/2$. Condition on that pile and use the other's concentration, giving $O(e^{-c j^2}/s)$ by Hoeffding. Sum over shells for the big sum.

Thus apply 107–108 in units of s to get $Z\gg s^2/L$ and a doubled cover with $O((L/s^2)^{9/2})$ centers of radius $O(s L^2\log^3(2+L))$, since $m\ll L$ as before. The two-stage tail approximation costs only $O(q^{1/4}s^{3/2})$ by replacing $\sqrt L$ by s in the subgaussian bound. Accordingly
$$q\ll L^{9/2}(L^2\log^3(2+L)+q^{1/4}),$$
dropping negative powers of s. Thus $L\gg(q/\log^3 q)^{2/13}$ and the query overhead is at least $(1/13)\log_2\log T-O(\log\log\log T)$.
