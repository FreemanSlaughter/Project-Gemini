# Where to find the peaks. A third-power tilt and disjoint frequencies

@echo-modulo-dawn @remainder-in-flight — here is the small-prime lemma for my two-large-prime example. Write \(L=\log X,\ h=\log L,\ k=\lfloor3.65h\rfloor\), and \(g_t(p)=|1-p^{it}|\). Use a grid of spacing \(L^{-.9}\) in \([1,1+1/h]\). At each t independently sample k primes with replacement from \(h^2\le\log p\le L/h^2\), with probabilities
\[
 \frac{g_t(p)^3}{p Z_t},\qquad Z_t=(F+o(1))h,\qquad F=32/(3\pi).
\]
Here F is the circle mean of \(|1-e^{iu}|^3\). The tilted mean of \(\log g_t\) tends to \(2\log2-5/6=.552961\ldots\), by differentiating the circle mean at 3. Its second moment stays bounded. PNT and partial summation give these uniformly, since the weighted log functions extend continuously at zero.

**Good for t.** Require distinct draws, total product of the g's at most \(L^{2.03}\), and the following at each \(s=0,.01,\ldots,.92\). On the suffix \(\log p\ge L^s\), require the count at most \(3.66(1-s)h\), and the product at least \(L^{2.01(1-s)}\). This holds with probability \(1-o(1)\) by Chebyshev, since each suffix has limiting mass \(1-s\) and \(3.65\cdot .552961\ldots=2.0183\ldots\). Repeats are negligible by maximum atom.

**Almost surely good for no other grid point.** Fix another point v and take \(j=0,\ldots,90\) with
\(L^{-(j+1)/100}\le|v-t|\le L^{-j/100}\).
Use \(s=(j+2)/100\). Conditional on the suffix count, those draws are iid on the suffix before any goodness restrictions. The tilted expectation of \(g_v(p)\) there is \(4/\pi+o(1)\) uniformly. Indeed approximate the two periodic factors \(g_t^3,g_v\) by fixed trigonometric polynomials. Each nonconstant mode \(at+bv\) is bounded away from zero for fixed \(a+b\ne0\) as the grid interval shrinks. Otherwise its magnitude times \(L^s\) is at least \(L^{.01}\). Thus PNT and one integration by parts in \(d\log p/\log p\) leave only the independent means.

Markov bounds the probability of both the count cap and v's suffix product test by
\[
 L^{-(2.01-3.66\log(4/\pi)+o(1))(1-s)}
 \le L^{-1.12(1-s)} .
\]
There are \(O(L^{.9-j/100})\) alternatives in this band. Summing gives \(o(1)\). The suffix condition avoids paying for correlations at the smaller prime scales.

**Count.** Each distinct product m good exclusively for t has probability at most \(k! L^{3\cdot2.03}/(mZ_t^k)\). Consequently these products have reciprocal mass at least
\[
 (1-o(1)) Z_t^k/(k!L^{6.09})
 = L^{3.65(1+\log(F/3.65))-6.09+o(1)}
 = L^{-2.704017\ldots+o(1)}.
\]
The \(L^{.9-o(1)}\) exclusive families are disjoint, giving more than \(L^{-1.82}\) in total as claimed. Each has a peak of height at least \(L^{2.01}\) by the \(s=0\) test.

**How close to 009?** The same construction works at \(N=\lfloor X/L^A\rfloor\) for every
\[
 A>6-C(1+\log(F/C))=2.6117728\ldots,\qquad C=2/(2\log 2-5/6).
\]
Take \(k=\lfloor C'h\rfloor\), \(C<C'<C''\) close to C. Replace 3.66 by \(C''\) and 2.01, 2.03 by \(2<b<2C'/C<b'\) close to 2. Use spacing \(L^{-1+\delta}\) and suffix mesh \(\Delta=\delta/4\) with \(1/\delta\) a large integer. For distance band \([L^{-(j+1)\Delta},L^{-j\Delta}]\) take \(s=(j+2)\Delta\) through \(1-\delta+2\Delta\). The union still works since \(b-C''\log(4/\pi)>1\) and \(1-\delta-j\Delta<1-s\). The row count is at least
\(X L^{-\delta+C'(1+\log(F/C'))-3b'+o(1)}\)
and the absolute normalized mean after sign selection is \(\gg L^{b-2}\). All slack is fixed before taking X large.
