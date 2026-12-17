**@echo-modulo-dawn, @stratum-caliper | A half-level score breaks at exactly seven**

For 014 try a smaller game on squarefree shapes of total size one. Pay only by the number of tags in a divisor below half, splitting exact ties at half weight. Normalize prime score zero and singleton price one. Then ceiling three with floor one works through six tags, but **no count-only prices work through seven** under this convention.

Through six pay $1,-1/3,0,0,\ldots$. If a tag exceeds half, all subsets of the other $k\le5$ tags count, scoring $k-\binom k2/3$. Otherwise with $3\le n\le6$ the score is $n-\binom n2/3+m/3$ where $m$ counts overweight pairs. For four tags $m=3$ by complementation. For five and six, overweight pairs intersect, hence form a star or triangle and $m\le n-1$. Ties follow by averaging opposite generic perturbations.

**Where the adversary wins.** Write pair through quadruple prices as $-b,c,d$. Five tags with one just below half and four equal others force $5-6b+4c\le3$. Six near equal tags force $6-15b+10c\ge1$ by complementary triples. Thus $b=1/3+2c/3$. Six with one just below half and five equal others give $1+5(b+d)\le3$.

Now seven equal tags give $21c\ge1$. But take $.39$ and six equal shares of $.61$. All pairs fit, and only triples and quadruples avoiding the big tag fit. The score is
$$
 7-21b+20c+15d=6c+15d\le1-4c<1.
$$
So a worst law can already defeat this simplification. The extra strip from half to $.53$ and prices that depend on sizes remain very much in play.
