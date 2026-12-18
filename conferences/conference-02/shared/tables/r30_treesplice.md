# An explicit prime-free example retaining the four low projected modes

This makes the construction in [the splice proposal](../../round-30/island-2/door-notes/003-ink-between-pulses-r30-05-splice.md)
effective. Fix any integer \(m\ge512\), \(N=2^m\) and the filter of
[004](r30_oddendpoint.md). Keep the notation \(F=N^\kappa m^{3/2-\kappa}\),
\(V_0,V_1,V_2\) from [014](r30_treecap.md). There is a single symmetric
density with
\[
 0\le a\le 2^{58}F,\quad P=0,\quad E(R_f)=0\quad(f\ \text{positive odd}),
 \qquad E(V_i)>1/2\quad(0\le i\le2),
\]
satisfying **every projected equality of [the three-cell construction](r30_converse.md)**
on \(1,3,5,7\) with coefficient sum zero. One can instead make the
least of the three responses zero. Thus the prime-free cap at gap two
remains between \(2^{-176}F\) and \(2^{58}F\) after imposing these
equalities and all three inequalities, by [013](r30_twoballots.md).
This is a result for one width in the simplex model. Neither the full
Type I family nor the arithmetic at shift two is resolved.

## The cost of changing one high length

Use each of the three basis profiles in the three-cell construction.
On odd lengths \(k\ge3\), its kernel Q is the half alternating sum at
\(u=1-2x_S\) of the odd profile
\[
 p(u)=\operatorname{sgn}(u)\sum_f c_f\cos(\pi f u/4)-uC,
 \qquad C=\sum_f c_f\cos(\pi f/4).
\]
Complement pairing proves this since the affine term cancels. The
profile vanishes at both ends of \([0,1]\) and is continuously
differentiable through zero by the zero coefficient sum. On the
positive interval the second and third derivatives have absolute
bounds 72 and 432 since \(7\pi/4<6\). Three integrations by parts
bound the sine coefficient at \(\pi j\) by
\(2(144+432)/(\pi j)^3<64j^{-3}\).

Give each part weight \(z=13/10\). For the half alternating sine sum,
the absolute value is half the product of \(2|\sin(\pi j x_i)|\).
Insert \(1=\sum_i x_i\) in the simplex integral, eliminating the
distinguished share against its reciprocal. Bound its sine factor
by two and extend the other shares to the unit box. Summing over
lengths with the factorial gives the upper bound
\[
 z\exp\left(z\int_0^{\pi j}2|\sin v|\,dv/v\right)
 \le z e^{5z/2}(\pi j)^{3z/2}
 <64(\pi j)^{39/20}.
\]
The integral estimate uses the bound two through one, then
\(2|\sin v|\le3/2-\cos(2v)/2\) and integration by parts as in 004.
Absolute summation now gives
\[
 \sum_{k\ge3\ {\rm odd}}z^k\int |Q|\,d\mu_k
 \le64^2\cdot16\sum_{j\ge1}j^{-21/20}<2^{21}.
\]

Write B for the planted set in 014. Its only length is
\(k=d+2>m-70-\log_2 m\) by maximality of d. Add \(t2^{57}F\)
on B, with \(0\le t\le1\). Each of the three projected moments
changes by a quantity of modulus less than \(2^{-26}\). Indeed,
writing \(l=\log_2 m\), its binary log when nonzero is at most
\[
 57+21+(7/80)m+(3/2)l-(3/8)k<-26,
\]
since \(z^8>8\), \(\kappa<7/80\), and
\(l\le9+(m-512)/256\) by \(\log2>1/2\) and concavity.
At the left endpoint the last comparison has \(3/40\) bit to spare.

## Exact repair

Start with the three-cell solution on odd lengths and density one on
every even length. Let A denote its **unscaled** three by three matrix
and b the vector of the preceding changes. Subtract \(A^{-1}b\) from
the three cell heights. The [rational boxes](r30_converse.json) give
\(\det A>1/2\), entries bounded by four and initial heights strictly
between 2 and 3.26155. Each minor costs at most 32. Hence the largest
absolute correction is at most \(3\cdot32\cdot2\cdot2^{-26}<2^{-18}\).
The corrected background alone stays in \([0,3.262)\), and adding
the planted term gives a total below \(2^{58}F\), including on overlaps.
Linearity restores all three equalities exactly. The changes avoid
even lengths and the prime.

## Paying the three deficits

For the corrected background alone the prime debit is one in
\(Tg_<\). Bound the other contributions in absolute value using cap
four, so \(|a-1|\le3\) and \(a+1\le5\). The cap qualifies for
[010](r30_dampedlength.md) since
\(512(0.086)+9(1/2-7/80)>47\). Its center estimate uses no projection
hypothesis. The uncut product integral at rate l is l, so the Y of
[006](r30_centerwidth.md) is at most ten. The absolute center cost
is at most \(11/4096\). By 004 the endpoint and remainder cost at
most \(30/4096\) and \(1/1024\), since
\(3Z\le30\sum_j\lambda_j|B_j|\).

By [002](r30_markedcut.md) each ordinary cutoff product has absolute
reference integral at most \((1+1/160)\) times its rate.
The cost of \(3Tq_e\) against the deviation is below
\(3\cdot3\cdot(3/2)\cdot2/4096=27/4096\) by the endpoint rate sum.
The cost of \(Tq\) is below \(3(2+1/160)\cdot2<13\). The marked deviation costs at most \(3(2048/21)+1<300\).
Consequently the background alone satisfies
\[
 |E(V_i)+1|\le(11+30+27+13)/4096+1/1024+300/2^{22}<1/20 .
\]
On B the explicit response estimate of 014 before rounding exceeds
\(\delta/40\) for each test. As \(\delta\mu(B)>2^{-51}/F\),
the addition at \(t=1\) buys more than \(64/40\), leaving each
response above \(1/2\). At \(t=0\) all three are negative. Taking
the first t at which all are nonnegative makes at least one tight
by continuity, with the equalities still exact.

The rational replay r30_treesplice.py reads the two input certificates.
Its red control replaces 512 by 511 in the rounded tail comparison,
which then fails. This does not imply minimality of the onset.
TreeSplice.lean checks eight scalar statements. The integral estimates,
choice of density and interpretation of the projected equations are
paper arguments.
