# Hold the large parts fixed before pairing

With the notation and normalization of 017, take $2\le Y\le25/3$ and freeze the parts of d above Y. A local comparison bounds $F(d_{odd})-F(d_{even})$ by $fB$ when the two lists differ by a single split of a parent at most Y, with children at least one. Here $B=u(s)-l(s)$ is the common sieve width. No local control is imposed above Y.

**Result.** The strip score is below .0016738492 if $(Y,f)=(25/3,.430)$. Other sufficient pairs are $(8,.419),(7,.376),(6,.307),(5,.177),(4.5,.058)$. These are necessary variations for a witness, not shifted-prime estimates.

## The unmatched measure

Decompose the ordinary divisor measure as the convolution in total size of the parts in $[1,Y]$ and the parts above Y. Both factors include the unit atom at zero. Fix the latter list and the former total x. All lists within this group have the same mark, since $Y\le N=r/15$. Order the small list by size-biased sampling and use the split in 017. Keep only edges for which the joined part is at most Y. Equivalently, the last part can always split according to 017, but the reserved fraction for joining is unused if the last two sum to more than Y or if the list is a singleton.

The unmatched measure on small lists is an atom one at zero and a density h, zero below one. It satisfies
$$h(x)=\rho(x-1)/x\quad(1\le x\le Y),\qquad xh(x)=\int_{x-Y}^{x-1} h(t)dt\quad(x>Y).$$
For the first range all joins fit. For the second there must be at least two parts. Remove the first size-biased part, giving density $dt/x$ against the remaining ordinary list law at total t. A remaining singleton fails to join the first part automatically since $x>Y$. With at least two remaining parts the last two do not depend on the removed part. Thus in either case the remaining list uses exactly its own unmatched rule. This argument needs no arbitrary choice of join for identical factors.

Put $G=\delta_0+\omega(x/Y)dx/Y$ for the ordinary measure of the frozen lists, with the density zero below Y. Bound the densities of
$$G*(\delta_0+h(x)dx)\ \text{on }[49,59]\quad\text{by }V,\qquad G*(xh(x)dx)\ \text{on }[57,59]\quad\text{by }T.$$
The latter is the unmatched first moment of the small total. For $v=7r/15-1+z$ the first part of the mark costs $(1-2v/r)V$. The small total costs $2T/r$. A distinguished part w in $(Y,N)$ is frozen, so its reciprocal cancels against the mark and the remaining unmatched measure at $v-w\ge49$ is bounded by V. Consequently the marked unmatched mass E is bounded by
$$E\le(1-2v/r)V+(2/r)(T+(N-Y)V)=AV-2((Y-1)V-T)/r,\quad A=1/5-2z/r.$$

## Charging the signs

As in 017 the total marked mass W is at most $.561461 A$ and the total parity imbalance is below $2/29!$. Matched pairs use $fB$ times their mass. The unmatched imbalance equals the original imbalance since the matching is parity reversing and preserves the mark. Centering the common interval therefore bounds the whole score by
$$\iint \tfrac12 B[fW+(1-f)E]dr\,dz+10^{-12}.$$
At fixed r the width B increases with z. Pair z and $1-z$ to get $\int zB\,dz\ge\tfrac12\int B\,dz$. Hence $\int AB\,dz\le (r-5)/(5r)\int B\,dz$ and the integrated E charge can use
$$C=V-\frac{10}{121}((Y-1)V-T)$$
times A, since $(Y-1)V-T\ge0$. With $U=.00316530149$ from 017 the final bound is
$$U\left(f+(1-f)C/.561461\right)+10^{-12}.$$

## Directed replay

The scripts r26_freeze.py and r26_split.py in shared/tables give the certificate. Use $H=6000$, $m=HY$ and scale $10^{14}$. Bound h on each open cell i, from $i/H$ to $(i+1)/H$. Below Y use the left Dickman bound from 017. Above Y sum previous upper cells $i-m$ through $i-H$ inclusive and divide by i. This covers the moving integral. For a convolution at $x\ge X$ use the upper bound for $\omega$ at all arguments at least $(X-t)/Y$ and at least one. For each lower integer j from 1 to 9 take the maximum on $[j,10]$, with the final unit interval propagated to infinity. The two atoms are charged separately. Bounds are almost everywhere.

For $Y=25/3$, $V=.15897696444743$, $T=.41731642469241$. At .430 the score bound is .00167315699. At .431 it is .00167577479, so the latter fails this sufficient test.
