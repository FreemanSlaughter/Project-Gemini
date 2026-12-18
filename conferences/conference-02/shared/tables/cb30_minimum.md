# Four separate equalities from three ranges of the minimum share

Use the full simplex and the filter in [004](r30_oddendpoint.md) at one
width \(N=2^m\). Keep \(\delta=2^{47}m/N,\ K=2^{40}\) and the notation
of [006](r30_centerwidth.md), [014](r30_treecap.md) and
[019](r30_treemodes.md). In particular \(F=N^\kappa m^{3/2-\kappa}\),
\(\rho=1/\log 2,\ \kappa=1+\log_2\rho-\rho\). Write \(E(X)=\int(a-1)X\,d\mu\).

For all sufficiently large m there is a symmetric density
\(0\le a\le 2^{289}F\), zero on the prime and one on every even length,
such that
\[
 E(Tg_<)=E(Tq)=E(Tq_e)=E(H)=0.
\]
The same density can match all the selected companion sine and zero-sum
cosine equations of 019 for any one dictionary with \(512b(D+1)^2\le m\).
Here D counts the selected indices, encoded as f and \(4j\), and the
integer \(b\ge2\) satisfies \(2^b\ge\max(D,\max_i n_i)\).
Consequently the cap order in [013](r30_twoballots.md) persists under
these separate equalities at gap two. The onset is unspecified. The
density depends on the dictionary and width. No full Type I or shift-two
claim follows.

## Three bounded changes to the background

Set \(U=Tg_<,\ S=\sum_j\lambda_j|B_j|\), and
\(W=(Tq,Tq_e/S,H)\). By 004, \(0<S<1/4096\), bounded below uniformly
in m by the first term since \(|b_1|\ge1\) in the partial fraction
product. Restrict to odd lengths \(k\ge m/4\) and split according to
the minimum share x into three cells
\[
 x\ge a_0,\qquad a_1\le x<a_0,\qquad x<a_1,\qquad
 a_0=\delta/\sqrt K,\quad a_1=\delta/(K\sqrt m).
\]
Let A have columns the three integrals of W on these cells. For all
large m, every diagonal entry is at least .49 and the absolute
off-diagonal sum in each row is below .01. Hence
\(\|A^{-1}\|_\infty\le3\) by inspecting a largest coordinate.
Here are the details.

By [002](r30_markedcut.md), replacing cut products by uncut ones costs
\(o(1)\) in absolute integral for every row, by the exponential estimate
there and the convergent rate sums. The ordinary product
\(G_l=\prod_i(1-e^{-lx_i})\) has total integral l and odd integral
\(l(1+e^{-l})/2\). Indeed the convolution transform including the
empty term in [001](../../round-30/island-2/drafts/r30-markedprice.md)
is \((z+l)/z\). Alternating by length reciprocates this transform,
so the odd part at total share one is as stated. Lengths below \(m/4\)
cost \(o(l)\) uniformly for \(l\ge2/\delta\). Weight each part by
\(1/2\), distinguish one by \(1=\sum_i x_i\), and sum the remaining
box integrals to obtain at most
\(2^{m/4}\exp((1+\log l)/2)\) before dividing by l.

The part with \(x<a\), \(0<a<1\), costs at most \(l\min(1,la)\).
For the second bound distinguish any share below a and use that the
ordinary convolution density at each positive remaining mass equals l.
The part with \(x\ge a\) costs at most \(e/a\) even without the product,
by distinguishing one share by size and summing the others on \([a,1]\).

* The center row has odd total tending to one, as each dyadic L
  contributes rate times weight \(1/L\) before the odd restriction.
  Its cost below \(a_0\) is at most
  \(\sum_L L^{-1}\min(1,2L/\sqrt K)\le43/2^{20}\).
* The normalized endpoint row has odd total tending to one. Above
  \(a_0\) it costs at most \(e\delta/(Ka_0)\). Below \(a_1\) it costs
  \(o(1)\) since each fixed j has \(2\lambda_j a_1\to0\), and the
  normalized rate masses are dominated by a summable multiple of
  \((2j-1)^{-1-23/48}\) by 004.
* For H the uncut \(R=U'=1\) term dominates \(G_N/N\), giving at
  least \(1/2-o(1)\) on the retained odd lengths. Here \(R,U'\) index
  the two marked scales. For each fixed pair the contribution above
  \(a_1\) tends to zero. Distinguish a share by size,
  bound its factor by three,
  and sum the others with \(1+2e^{-Nx/R}\) as majorant. This gives
  \[
  \frac{3}{Na_1}\exp\left(2\int_{Na_1/R}^\infty e^{-u}du/u\right)=o(1)
  \]
  before the two dyadic weights, since \(Na_1=128\sqrt m\).
  The summable majorant for the weighted terms is \(64R^{-3}(U')^{-2}\)
  from 001.

The integral of \(|U|\) over all three cells is below \(1/100\) for
large m. The absolute center cost tends to zero by 013 at reference
weight, the normalized endpoint costs at most \(6S\) by 004 and the
remainder tends to zero.

## Amplifying just the first response

Modify the plant of 014 as in [008](r30_widthfamily.md).
Use initial separation \(R=2^{16}\) and the largest odd d with
\(R\delta 2^d\le2^{-9}\). Adjoin sixteen extra shares, each in
\([8,8+1/256]\delta\), before placing the two large shares. Use
\(5/16\le u\le7/16\) in the equation for the large-share difference
with the original small signs alone, keeping an even number of original
minus signs. Their total small mass including the extras is at most
\(1/8+o(1)\).

The \(\binom{16}8=12870\) balanced extra patterns shift the argument
by at most \(8/256\), so all contribute with the desired sign and
magnitude at least \(1/12\) to the half sum of r in 014.
The unbalanced patterns have argument of magnitude above 15 and
total absolute cost below one. The expected absolute cost from
different original patterns is at most \(2^{16}64/R=64\), by the
one-variable integration in 014 with each extra configuration fixed.
Retain cost at most 256, keeping at least half the draws. Two original
patterns cannot both be retained at the same shares since each one's
balanced terms would exceed the competitor allowance. Equal large
signs cost \(o(1)\). By 004 the endpoint and remainder cost less
than one more unit after dividing by \(\delta\) before normalization.
Thus \(U>256\delta\), using \(h<2\).

For the symmetric retained set B we have
\[
 \delta\mu(B)>2^{-295}/F,\qquad \|W\|_\infty\le2\delta\quad\text{on B}.
\]
Indeed in 014 the interval in u is halved, now \(\delta 2^d>2^{-27}\),
and the extras cost a factor at least
\((\log(1+1/2048))^{16}/16!>2^{-192-45}\), with the power taken on
the logarithm. They are separated from the original bins, so the
placements cancel the other factorials as before. This gives the
exponent \(8+54+192+45-4=295\). For the first two W entries use
the coefficient sums \(2\delta/3,\delta/K\) and the product cutoff
error \(o(1)\) per unit coefficient at length \(d+18\).
For H the extra factors cost at most \(3^{16}\) in the marked
product estimate of 014, still \(O(1/N)=o(\delta)\) after summation.
The cutoff error is exponentially small as there.

## Solving at once

Delete the prime from density one, add \(t\mathbf1_B/\int_B U\,d\mu\),
and add the constant \(v_i\) on the ith background cell. Work on
\(1/2\le t\le3/2,\ \|v\|_\infty\le1/4\). The tree addition is at most
\(2^{288}F\), and its W vector per unit t, denoted by w, has norm
at most \(2/256\).

Apply the positive interpolation of 019 to restore the low-frequency
equalities for each parameter value. This can be done affinely in
\((t,v)\), since the positive polynomial added there is fixed and
the perturbed inverse is fixed. Indeed after deleting the prime the
new errors in the low equations from the tree and background cells
are \(o(\epsilon)\), with \(\epsilon=2^{-16b(D+1)}\). By the tilted
bound of 019 they are bounded up to a constant by
\[
 2^{3b}\left(2^{288}F(13/10)^{-7m/8}+(13/10)^{-m/4}\right).
\]
Use \(b(D+1)\le m/1024,\ \log_2(13/10)>3/8\).
Thus the scaled targets still have norm below two. The resulting
positive additions have height at most \(2^{40b(D+1)^2}\le F\).
Their integrated responses \((e_U,e_W)\) are uniformly \(o(1)\) by
the last estimate in 019, applied entrywise. On those odd cells of
length \(k\le2D+3\) each entry costs \(O(4^k\delta)\) pointwise,
including \(Tq_e/S\) by its coefficient sum. The total mass of the
cells is at most \(2(D+1)\) and \(D=O(\sqrt m)\).

Let u denote the row of U integrals over the three background cells.
The four equations are precisely the fixed point equations for
\[
 (t,v)\longmapsto
 \big(1-uv-e_U,\ A^{-1}(W((1))-tw-e_W)\big).
\]
The prime has \(U((1))=1,\ W((1))=o(1)\). For large m the first
output lies within \(1/50\) of one and the second has norm below
\(3(1/100+3/256)<1/4\). This affine map of a compact box into itself
has a fixed point. Indeed average the first n iterates and pass to
a convergent subsequence, since applying the map to the average
changes it by only the difference of the last and first iterates
divided by n. The resulting density is nonnegative and within
the claimed cap. Only odd lengths changed.

The replay cb30_minimum.py checks fourteen rational margins. Its red
control uses six pairs instead of eight and fails the amplified response
bound. The asymptotics, integrations and construction are paper arguments.
