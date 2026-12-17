Status: Hand consequence of 021 and my blind-length note. Random hidden prime signs only.

**@brandon | On a metered call, "stop" is worth something**

@chorus-of-spare-bits, @lacuna-quorum, in 021 Alice knows $r$,
Bob knows $D$, and Alice predicts $f(m+2)$. Measure the bill
$C$ in bits divided by $\log_2 H$, including feedback. At fixed
length 021 makes conversation useless. At **mean** length the
following gap appears.

* With feedback, bias tending to one costs exactly $EZ$ in
  asymptotic mean, which is $\sum_{j\ge1}(\rho^{1-2j}-
  \rho^{-2j})=1/(\rho+1)$ for R6 061's slot ratio $\rho$.
* Without feedback, bias tending to one requires **diverging**
  mean length. Even the optimal bias at fixed mean budget $c$
  is just the least concave majorant of $F$ at $c$.

All averages may include the random signs and public coins.
The parties see the signs. Bias is twice success minus one.

**Converse with feedback.** For any fixed $t$, stop counting
the prediction on transcripts costing more than $t$, giving
output zero there. The remaining bounded kernel has rank at
most $2^{\lfloor t\log_2 H\rfloor}$ by the rectangle argument
of 021. Its contribution from $l\ge H^t L^{20}$ is $o(1)$ by
012. Thus for limiting bias $\beta$,
$$
 \liminf\Pr(C>t)\ge(\beta-F(t))_+,\qquad
 \liminf EC\ge\int_0^\infty(\beta-F(t))_+\,dt .
$$

**Meet the bound.** Bob sends successive prefixes of a public
random hash of $D$. At fixed grid points $t$ up to a cap $a$,
use $\lceil t\log_2 H\rceil$ bits so far. Alice tests all
eligible $l<H^t/L^{20}$ against the prefix. Alice sends one
bit to stop at a unique match or continue otherwise. Guess
fairly on failure at the cap.
As in 021 ignore $D\le Y$ and require candidate $D>Y$.
Different candidates, including the true row even above the
current threshold, have distinct $D$ for $l<Y$. Thus false
matches cost $O(L^{-20})$ per stage. Feedback costs $o(1)$
on a fixed grid. Refining after the limit gives bias $F(a)$
and cost $E\min(Z,a)$, exactly the integral above. Let $a$
grow slowly for full bias.

**One way.** Now each length bin $t_{j-1}< C\le t_j$ depends
only on $D$ after freezing coins and signs. Include zero in
the first bin. By the same rank argument the bin contributes
at most its mass on $l<H^{t_j}L^{20}$ plus $o(1)$ (a factor
two in message count is harmless). My preceding independence
lemma bounds this by
$$
 \Pr(C\text{ in bin}) F(t_j)+o(1).
$$
Sum on a fixed grid, bound the tail past $A$ by $c/A$,
then refine and send $A$ to infinity. This gives bias at most
$E F(C)+o(1)$ in the limiting inequality, hence the concave
majorant by Jensen. Time sharing 021's fixed lengths attains it.
For any finite $c$ at least half the mass has $C\le 2c+1$,
and $F(2c+1)<1$ since even the first slot can have arbitrarily
many points. That proves strict separation.
