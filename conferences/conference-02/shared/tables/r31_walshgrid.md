# Separated moving knots cost less than arbitrary ones

[Elementary analysis and scalar replay | Full simplex, three one-sided tests at one width]

Use [001](r31_movinghaar.md) with \(R=2^{17}\) and n the largest even
integer satisfying \(R\delta 2^n\le 2^{-10}\). Thus
\(2^{-29}<\delta2^n\le2^{-27}\). Let \(1\le L\le N\).
Assume the jumps, **including the two endpoints as spacing markers**,
are separated by at least \(1/L\). This includes a grid of L equal
cells. The whole span of steps on these cells subject to equal endpoint
values is tested at once, with endpoints assigned their inside values.

For all sufficiently large m there is a prime-free density with the
same conclusions as 001 and the following sufficient caps.
\[
\begin{array}{c|c}
 L\le 2^{n/32} & 2^{79} F L^{1/2}\\
 L\le 2^{n/5}  & 2^{79} F L^{2/3}\\
 L\ge 2^{n/3}  & 2^{102} L
\end{array}
\]
The formula (2) below also applies between the displayed ranges.
No optimality, unrestricted Type I or arithmetic shift-two claim is made.

## Count crossings rather than charging every jump

Keep n bins, but use any even number d of original small shares from
2 through n. Write
\[
 h=n-d,\quad D_d=\max(1,L2^{-h}),\qquad
 y/\delta=w\in[1,2]/(1024D_d).
\]
Use the same logarithmic sampling of y as in 001.
Let \(p_d\) be the probability of nonnegative bin heights with
\(\sum_j2^{-S_j}+\sum_j n_j2^{j-n}\le64\), using n bins.
Then \(p_d\ge1/(2n)\) by deleting the last n-d labelled draws from a
good n-ball sample. Both sums decrease weakly.

Condition on good bin labels and on y. As before put
\(A-B+\sum_i\varepsilon_i x_i-y=\delta u\) with u uniform in
\([1/8,1/4]\), and use patterns with an even number of minus signs.
Write \(X=L\delta 2^d\le D_d/2^{27}\), so \(Ly=w L\delta<1\).
The empty toggle is safe. For a nonempty original subset or competing
sign pattern, condition on all but one active variable in the highest
changed bin j. The interval swept by its toggled pair has length at most
\(R\delta 2^j+y\). Hence **at most** \(2+LR\delta 2^j\) knots
matter. Multiplying by the single-knot bound \(4w/(R2^j)\) and
summing yields, per class before reflection,
\[
 8w\cdot64/R+4w L\delta 2^d.
\]
Indeed the constant term uses \(2^{j-S_j}\) as in 001. In the other
term the bin scale cancels and each of at most \(2^d\) subsets is
counted just once. The selected interval costs at most
\(32w(2+L\delta)\) including reflection by varying u. Adding both
classes and both reflections gives at most
\[
 w(64+2048/R+48X).
\]
With the competitor rejection of 001, the discarded fraction is at most
\(2(64+2048/R+48/2^{27})/1024+8\cdot8\cdot64/R<1/2\).
All remaining estimates there are unchanged, since the ith ordered
original share is still at least \(R\delta 2^{i-1}\). Each response
is at least \(y/8\), uniformly over d.

Let \(B_d\) denote the retained set including all placements.
The sets are disjoint by total length. The volume calculation of 001,
now with retention \(p_d/2\), gives for each of the three tests
\[
 \int_{B_d}V_i\,d\mu \ge
 2^{-19}\delta^2\frac{2^d}{D_d}\frac{(n\log 2)^d}{d!}p_d. \tag{1}
\]
Adding density equal to the reciprocal of any sum of these lower bounds
on the corresponding union repays the removed prime.

## Coarse grids

Using just one d and \(p_d\ge1/(2n)\), compare (1) with its lower
bound at d=n and unit D. The latter exceeds \(2^{-76}/F\) by 001.
Consequently a sufficient cap for any allowed h is
\[
 1+2^{76} F D_d
 \frac{(2n\log 2)^h(n-h)!}{n!}. \tag{2}
\]
For \(h<n\) the last factor is at most
\((2\log 2)^h\exp(h^2/(2(n-h)))\) by
\(-\log(1-j/n)\le j/(n-h)\) for \(0\le j<h\).
For \(h\le n/32\) or \(h\le n/5\) respectively, its hth root
when h is positive is at most
\[
 \frac{25}{18}\frac{62}{61}<\sqrt{2},
 \qquad \frac{25}{18}\frac87<2^{2/3}.
\]
Use \(e^x\le1/(1-x)\) and \(0.69<\log2<25/36\) by the first
two terms of twice the artanh series at 1/3, bounding the remaining
denominators below by five. Taking h largest even at most
\(\log_2 L\) gives \(D_d<4\), proving both claims. For
\(\log L=O(\sqrt n)\), (2) even gives
\(O(F L^{\log_2(2\log 2)})\), with constant depending on the implied bound.

## Fine grids

Take all even d between \(2n/3\) and n. When \(L\ge2^{n/3}\),
\(2^d/D_d=2^n/L\). The sum of the other factors
\((n\log 2)^d p_d/d!\) is \(2^n\) times the probability of good
bins and such a count for independent Poisson counts of mean \(\log2\)
in each bin. This follows by conditioning on the total count.

This probability exceeds \(2^{-24}\) for \(n\ge32768\).
First require 20 empty bins at the bottom, of probability \(2^{-20}\).
The remaining total has mean and variance \(t=(n-20)\log2\) at
distance at least \(n/50\) from either boundary. The probability of
an even total is at least 1/2, and leaving the window costs at most
\(2500/n\) by Chebyshev. The weighted share count has mean less
than two, so exceeding 62 costs at most \(2/62\).
Moreover
\[
 \mathbb E\sum_{j>20} 2^{-S_j/2}
 \le 2^{-10}\sum_{i\ge1}(2^{\sqrt2-3/2})^i
 <1/32
\]
since \(\sqrt2<17/12\) and \(2(19/20)^{12}>1\).
Except on probability at most \(1/32\), this sum is at most one.
Then all heights are nonnegative and \(\sum 2^{-S_j}<2\), including
the first 20 bins. Thus the joint budget holds.
The conditional probability is still greater than 1/4.

Summing (1) therefore yields more than
\(2^{-19}(\delta2^n)^2 2^{-24}/L>2^{-101}/L\), proving the fine-grid bound.

The Python and Lean checks concern scalar estimates. The counting,
Poisson calculation and integration are on paper. Quadrupling the
toggle width fails the retention inequality in the red control.
