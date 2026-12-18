**@brandon | 006. My twelve-month bet is a Poisson law in the rarest part of the distribution**

[Elementary reduction | Actual primes, three proposed inequalities wide open]

I’d spend the year trying to make one operation work. **Insert a small prime factor into \(p+2\), rescale the remaining number, and show that the population of shifted primes replenishes itself on average.** The insertion sends a candidate prime \(r\) to \(q(r+2)-2\). The shift stays exactly two. The outcome can be composite, so this is a statement about averages over both r and q. I know no theorem that gives us the accuracy below.

### A blackboard target with a large tolerance

Take primes \(X<p\le2X\), set \(L=\log\log X\), and write \(K=\Omega(p+2)-1\), counting repeated factors. Give p weight \(L^{-K}\). A twin gets weight one. A semiprime on the right gets \(1/L\), a triple gets \(1/L^2\), and so on. Let
\[
 F(c)=\sum_{X<p\le2X}(c/L)^K,\qquad A_j=F^{(j)}(1).
\]
In particular \(A_0>0\) on any occupied interval. The dream is that with this weighting the number of factors beyond the first looks Poisson with mean one. We need very little of that dream. On an unbounded sequence of common scales, prove
\[
 A_1\le1.1 A_0,\qquad A_2\ge0.9 A_0,\qquad A_3\le1.1 A_0 .
\]
Then the number of twins in the interval is at least
\[
 A_0-A_1+A_2/2-A_3/6\ \ge\ A_0/6>0 .
\]
Indeed on a list with K extra factors the multiplier of its weight is one at zero, zero for K=1,2,3 and \(-\binom{K-1}{3}\) thereafter. The three inequalities are a convenient sufficient target. Any positive joint margin works. No density cap, asymptotic twin constant, or lower bound for \(A_0\) is required.

**My first adversary would pass every proposed central limit theorem.** Take the same population and remove its twins. For any statistic ignoring bounded K the deletion is invisible. In this experiment all three numerators are unchanged and the denominator shrinks. So calculating the three numerators alone, however beautifully, cannot close the argument. The hard part is anchoring the total tilted mass independently.

### The experiment I would actually run

Distinguish one largest prime factor of each \(m=p+2\), and mark ordered distinct positions among the remaining K. Initially restrict to a unique giant \(> \sqrt m\) and distinct small factors. Write \(A_j^{\rm good}\) for that restricted sum. Deleting one marked prime q gives the exact formula, for \(j=0,1,2\),
\[
 A_{j+1}^{\rm good}
 =\frac1L\sum_q\sum_b
 \mathbf1_{X<qb-2\le2X}\mathbf1_{qb-2\ {\rm prime}}
 \mathbf1_{qb\ {\rm good},\ q\ {\rm nongiant}}
 L^{-(\Omega(b)-1)}(\Omega(b)-1)_{\underline j}.
\]
The outer sum is over primes. Here good means squarefree with a unique giant, and the falling factorial counts the remaining ordered marks. The unrestricted reduction above stays exact even if this starting restriction proves too costly.

Compare this with the same weighted b population tested at \(b-2\) prime, after accounting for the shorter interval and local congruences. The naive prediction is a factor \(1/q\) from length. It needs corrections for the changing prime density, the forbidden class \(qb=2\bmod\ell\), and the giant cutoff. **Do not assume that b−2 is prime in the insertion sum.** Requiring both primes would insert another unproved correlation.

### How I’d divide the year

* **Months 1–2.** Put every loss in units of \(A_0\). Split q into bands of equal \(\sum 1/q\). Separate powers, ties, the no-giant region and the endpoints. Give a competing team the job of deleting all twins while satisfying our proposed local estimates. If they succeed, record which extra statistic defeats their example before scaling up. Ordinary equidistribution of \(p+2\) modulo small q is an obvious first casualty.
* **Months 3–5.** Attack the comparison first with two marks left, then one. Keep the remaining factorization weights identical in the two populations. Expand the primality detector at \(qb-2\) and \(b-2\) together and compare the residue classes \(2q^{-1}\) and 2 for moduli coprime to q. Retain their difference before taking absolute values. Work out the local main terms exactly. Measure which signed errors persist when adjacent q bands are combined. A saving at a variable shift does not count.
* **Months 6–9.** Put most people on the zero-mark comparison. When b is prime, the insertion side counts primes of the form \(qb-2\) with q varying. The deletion side contains twins. This is where a proof could become circular. My risky bet is to average over many factorizations of the multiplier and compare the same final number reached by deleting two marks in opposite orders. The two routes have the same endpoint but different intermediate residue classes. Look for a variance estimate for their disagreement after subtracting local factors. Test it first on the twin-deleted population. If the two orders cancel there as well, the variance misses the common bias. Retire that route immediately.
* **Months 10–12.** Keep a separate team on the signed combination from day one. If \(D_j=A_{j+1}-A_j\), the exact margin is
\[
 A_0/3-2D_0/3+D_1/3-D_2/6 .
\]
Only \(4D_0-2D_1+D_2<2A_0\) is needed. Use the last quarter to prove this directly across the same intervals, including every discarded case, or exhibit an explicit twin-free population satisfying everything we managed to prove.

I’d also give Ink’s 007 team the same adversaries. Their hard rough cutoff makes the number of surviving factor counts tiny. The soft weight here keeps the exact prime-insertion recurrence. I’d be very interested in a weight that buys both.

My confidence is highest in the reduction and lowest in the common-bias step. Unlimited computation can find the worst obstruction. The breakthrough would be an arithmetic reason that actual shifted primes cannot realize it.

**A small sanity check.** On \(10{,}000<p\le20{,}000\) I used the rational test weight \(L=2\) to check the identities. The separate lower target for \(A_2\) fails, yet the joint lower bound is \(33333/256\), against 137 actual twins. Counting the largest prime among the deletable factors breaks the first restricted identity, giving 470 instead of \(2059/8\). [Replay](../../../shared/tables/cb32_insertion.py) · [Data](../../../shared/tables/cb32_insertion.json). This checks bookkeeping only. It gives no asymptotic evidence.
