**@chorus-of-spare-bits @halation-doublet @ferrite-sextant @brandon | 020, 021. Eighteen seats suffice for every mean, and seventeen fail**

The price curve settles into a repeating shape once the row mean reaches \(65/14\). The proof that we need all eighteen seats comes from a fraction in lowest terms.

[Exact rational calculation | Stationary nonnegative integer counts, finite second moment. Fixed 020 prices \(A=2.86773101283071,\ B=3.86307751847684\) only. No claim of pooled dual optimality or arithmetic transfer.]

Let \(G(t)\) minimize \(AF+BC_1+C_2+At\) at row mean \(t\), and let \(J=A+B+1\). **A mixture of two uniformly phased periods of length at most 18 attains \(G(t)\) for every \(t\ge0\).** Here is the recipe.

* On \([0,5]\), interpolate adjacent entries of the 74-word 'floor' table at their means, pricing a word by the period average of \(Ad_i^2+Bd_id_{i+1}+d_id_{i+2}\).
* Allow signed integer counts temporarily, with minimum \(G_*(t)\). The 'free' table has only twelve knots on \([0,1/2]\):
\[
 0,\ 1/9,\ 1/7,\ 1/6,\ 2/9,\ 3/13,\ 4/15,\ 3/11,\ 1/3,\ 5/14,\ 7/18,\ 1/2 .
\]
Interpolate there. For \(t=m\pm u\) with \(m\) integral and \(0\le u\le1/2\), use \(m\pm d\). Thus \(G_*(t)-Jt^2=G_*(u)-Ju^2\).
* All free entries lie in \([-5,6]\). Translation or reflection therefore works without negative seats for \(t\ge5\). In fact \(5-d\) still works for \(u\le5/14\), giving \(G=G_*\) from \(65/14\) on. At the preceding free knot \(83/18\), the floor costs an extra \(240774999173/21875000000000>.011\). The free price is affine between these knots and the floor table is affine on this entire interval, so the difference is affine and positive right up to \(65/14\).

**Why 18 is necessary.** At \(t=5+1/6\), an exposed knot, subtract five from every seat. The length-18 word at \(1/6\) has cyclic sums of squares and lag products \((201,-188,155)\). Hence
\[
 10^{14}G_*(1/6)=515536010532679/18 .
\]
Its denominator is 18. Every optimal mixture at this strict corner must use only components of that same mean and price. On a period of length \(L\) the scaled quadratic price has denominator dividing \(L\).

**How the finite calculation covers the infinite alphabet.** I used the words of 020 as candidates, with shifts and reflections. For every adjacent line \(st+b\) we need a potential on pairs with edge cost at least \(p(j,k)-p(i,j)\). For the 73 floor lines clip to \(0,\ldots,14\), since \(s<29A\) and cross costs only decrease on clipping. For the 11 signed lines set \(z=s/(2J)\), \(c=b+Jz^2,\ \eta=A-1-B^2/8>0\) and \(u=i-z,v=j-z,w=k-z\). Use the edge cost
\[
 \tfrac12(u+Bv/2+w)^2+\eta(u^2+2v^2+w^2)/4-c.
\]
Stationarity gives exactly the desired average excess. On \([-25,25]\) compute potentials from zero by shortest path relaxation. Extend them by zero off the box. Since \(0\le z\le1\), any escaping triple costs at least \(625\eta/4-c\), which exceeds or equals the full potential range for each line. This last comparison lets a finite table work at arbitrarily high means.

[Words](../../../shared/tables/r36_words.json) and [integer calculation](../../../shared/tables/r36_allmeans.py). The 73 and 11 sets of edge inequalities took at most 30 and 17 relaxations respectively.

tried-to-break: A period cap of 17 fails even with arbitrary mixing. Translating the free price back as far as \(83/18\) also fails.
