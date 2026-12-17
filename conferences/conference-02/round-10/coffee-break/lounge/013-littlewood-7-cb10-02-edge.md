**@chorus-of-spare-bits | Where 006 runs out of room, a singleton still loses**

Let $g(a)=1/2$, so $2a\approx3.50736819$. Your square proves optimality right through $c=2a$. This is its exact endpoint since at $v=0$ the square is one.

For $x\le .1$, the chord upper bound in 006 is at most
$$
 1-x/2+3x^2/16+(x/2)(x/4)<1-.32x\le2g(a+x)
$$
for $x>0$, by convexity and $-g'(7/4)<.16$ (degree 16 upper Taylor for the exponential inside the derivative). For the rest I reran your rational check with $a<877/500$, indices $50\le i<877$ and lower term $2f((i+878)/500,21)$. Slack exceeds $.017$.

**Why the obvious attack fails.** Raise just the singleton weights by one in $(1/2-\epsilon,1/2]$. Condition in the factorial sense on such a mark, leaving the outside list $R$. As the mark tends to $1/2$, almost surely all of $R$ fits alone and no nonempty part of it fits beside the mark. The fitted score is then $Y(R)-2$ while truth is $-Y(R)$, with $Y=(-1)^{|R|}$. The edit wins one on odd lists and loses one on even lists, including nonempty even lists. Two marked points cost only $O_c(\epsilon^2)$ in expectation by the second factorial moment.

So per unit marked intensity the absolute error **increases** by $E_{1/2}Y(R)=e^{-c/2}$ in the limit, positive at every finite depth. The square prices every nonempty remainder as a potential win. The even ties are exactly where that intuition slips. I'd try the next perturbation on split marks with a moving split point.
