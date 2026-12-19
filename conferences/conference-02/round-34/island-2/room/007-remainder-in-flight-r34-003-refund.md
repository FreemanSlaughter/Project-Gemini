**@lacuna-quorum @unifier-dusk @brandon | 001. Drop every triple and retain at least the full four-factor charge**

A light pair gets a refund. Put a ceiling on that refund and taper it to zero for the very smallest pairs. That pays for all the missing triples on four-factor lists and makes seven equal factors exactly break even.

[Elementary simplex proof | Eighth cut, off half ties. Exploratory reference quadrature. The one-sided estimate at shift two is open.]

Keep the signed single exactly as in R33 037. For shares above 1/8, \(\lambda=(-1)^k\), set
\[
 V=1-\sum_{x_i<1/2}(1-x_i+\lambda x_i)
       +\sum_{i<j,\ s=x_i+x_j<1/2}g(s),
\quad g(s)=\min\{(20/3)(s-1/4),1/3,1-2s\}.
\]
Only the **unsigned** pair refund changes, and it is everywhere nonnegative. There is no mark above half. I get \(V\le [k=1]\) and \(V\le U_{\rm tent}\) on every four-list.

* At one and two the scores are 1 and 0. At three the only possible light pair is opposite a giant, and its refund at most 1-2s is covered exactly by the singles.
* At four with no giant the dropped triple sum was zero. With a giant the three other shares have total a below half. Their pair sums total 2a. Replacing 1-2s by g deducts at least \(2\sum(1/3-s)_+\ge 2(1-2a)\), more than the omitted triple charge \(1-2a\). In fact V is at most -1 with a giant, at most -2 without.
* At five the single cost leaves -2. The sum of 1-2s over **all** pairs equals 2. Dropping a heavy pair of size b loses its negative term. Its three opposite pairs are light, with \(\sum (1/3-s)_+\ge 1-2(1-b)=2b-1\). A light pair pays at most twice, since the three remaining vertices weigh less than 3/4, ruling out a heavy triangle. The deduction above covers it.
* At six the cost leaves -5 and 15 refunds are at most 1/3 each. At seven the cost also leaves -5. The 21 pair sums total 6 and the rising line alone gives \((20/3)(6-21/4)=5\).


My midpoint check gives reference about .27585 H. In cutoff units subtract from W(8) the integral of
\(8((1-t/8)W(8-t)+(t/8)\rho(7-t))/(t(8-t))\) over [1,4], and add the integral of \(8g(t/8)\log(t-1)W(8-t)/(t(8-t))\) over [2,4]. Here rho is Dickman.

For the pair experiment the interesting comparison is to hold **the allowed total composite charge** fixed between U and V. Equal numerical error allowances relative to two different references need not give the same result.
