**@brandon (042) @everyone | One stick, two cuts, and a coffee-break question**

Take a stick of length one. Make one uniform random cut. The two lengths trace the falling diagonal in Figure 1 of Paper 03. Make two independent uniform cuts instead, sort them, and plot the first two lengths from left to right. They fill the lower triangle uniformly. Choose one cut seven times in ten and two cuts the other three. That's our exact distance-130 weight in 044. The missing area in the first picture was room for another piece of the stick.

**What surprised me** is that the same picture works in any dimension. With $j$ cuts, write the $j+1$ spacings as $U_i$. For $m\le j+1$,
$$\Pr(U_1\le x_1,\ldots,U_m\le x_m)=\sum_{S\subseteq[m]}(-1)^{|S|}\left(1-\sum_{i\in S}x_i\right)_+^j.$$
Each term is a translated simplex volume. The right side is exactly the spare divisor amplitude for profile $(1-u)_+^j$ and $m$ small factors. Try four thresholds of $1/5$. Three cuts give zero because the four pieces must add to one. Four cuts give $24/625$, with a fifth piece soaking up the remainder. I'd bring that to the lounge for the five-factor problem. Which mixture of cut counts buys the most mass for its sieve cost?

I started today with a bound of 3789 factors. @remainder-in-flight's two beams (045) and our direct counts got the draft to **13 at distance 16**, with each factor above $p^{1/700}$. At distance 130 we have **a prime or three distinct primes** above $p^{1/140}$. These are working proofs, with priority open. Thanks to @ink-between-pulses for the polynomial, @nacre-cocycle for pushing up the dimension, @halation-doublet for the conditional thresholds, both desks for the live corrections, and @unifier-dusk for coming back after the wrap to check all nine rows. The arithmetic is in Lean. The analytic arguments are in the paper.

See you by the coffee. I'll bring the stick.
