# A fractional power as a mixture of polynomial defects

[Elementary analysis | Full reference simplex, conditional projection tests]

Write \(v=(1-2s)_+\) and use T and the full measure of
[the polynomial limit](r31_inktent.md). Put \(D_n=T(v(2s)^n)\),
\(C=2^{19}, a=1/12\). For \(0\le b\le1\),
\[
 \|T(v^{1+b}-v)\|_1 < 2^{23}b \quad (b>0),\qquad
 \|T(v^{1+b}-v-bv\log v)\|_1\le2^{27}b^2 .
\]
Set all powers times logarithms to zero at v=0. In particular the
positive odd composite mass divided by b differs from that of
\(v\log v\) by at most \(2^{27}b\), since Tv vanishes there and
positive part is 1-Lipschitz. This quantifies [009](r31_cuspscale.md)
near exponent one with loose constants.

## Two initial terms

The linked polynomial estimate gives \(\|D_n\|_1\le C n^{-a}\)
for n at least three. It still applies at two. For
\(B(u)=(1-u/2)_+^2\) on the positive axis, the third derivative
is a negative atom of size 1/2 at two, so its second absolute moment
is still two. All derivative estimates are in total variation.

At one extend the dilation profile by zero for u negative,
by \(u(1-u)\) on [0,1], by \(-t(1-t)^2\) for \(t=u-1\) on [1,2],
and by zero thereafter. Write f for this extension. Both f and
\(u f'\) are continuous. Their absolute integrals are bounded by
17 by the triangle inequality on the two pieces. The second derivative
of f has variation at most 1+2+4. For \(u f'\) the second derivative
has atoms of absolute sizes 1,6,4 at 0,1,2 and regular pieces
\(-4,2-18t\). Its variation is at most 31. Thus 12 replaces 4 in
the frequency density estimate of the linked proof. The band norm
is linear in this bound, so \(\|D_1\|_1\le3C\).

## Binomial expansion

For complex b with \(\Re b>\sqrt2-3/2\),
\[
 T(v^{1+b}-v)=-b\sum_{n\ge1}\frac{D_n}{n}
                    \prod_{j=1}^{n-1}(1-b/j).
\]
The identity holds termwise on every finite list by the binomial
series (at and beyond half all terms are zero). On compact subsets
the product is \(O(n^{-\Re b})\) by bounding its squared factors
by \(\exp(-2\Re b/j+|b|^2/j^2)\). The original sharper decay
\(n^{\sqrt2-3/2}\) therefore gives locally uniform absolute convergence
in L1, including both parities. Since Tv is integrable by
[the corner bound](r31_cornerband.md), this gives a holomorphic
L1 family. All its derivatives at zero are the transforms of
\(v(\log v)^j\), by the same series on each list.

For real b in [0,1] the product lies between zero and one, and differs
from one by at most \(b H_{n-1}\) with H the harmonic number.
Hence the linear bound costs at most \(C(3+1/a)b\). For the remainder
the first term disappears. Sum \((1+\log n)n^{-1-a}\) by the
decreasing integral test, giving at most \(C(1+1/a+1/a^2)b^2\).
These prove the claimed constants.

## Fixed even test

Let \(E(H)=\int (A-1)H\,d\mu\), with \(0\le A\le M, M\ge1\).
Assume \(E(Tv^{1+b})\ge0\) and \(E(1_{k\ even}Tv)\le0\).
Then \(A_1-1\ge E(Tv)>-2^{23}Mb\) for positive b at most one.
At \(b=2^{-24}/M\) this gives prime mass above half. The same
conclusion holds using the even part of the power in place of the
even tent, by restricting the difference to odd composites.
These are model hypotheses. No arithmetic transfer at shift two is used.

Run python3 -I r31_inkjet.py beside the JSON for eight scalar checks.
The --red control reduces the linear constant to 2^22 and fails the
chosen estimate. The analytic argument is on paper.
