# Sharp rough cost of a jump and the price of repairing its average

[Elementary Fourier analysis and probability | Reference simplex, rough cutoff]

Write \(T h=\sum_S(-1)^{|S|}h(x_S)\). Use
\(d\mu=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)\) on lists of sum one.
Put \(\rho=1/\log2,\ \beta_*=\rho-\log_2\rho\) and
\[
 G(t)=t^{\beta_*}/(1+\log_2 t)^{3/2}.
\]
Let h be a finite step function with inside endpoint values, and
\(h_p(s)=(h(s)+p h(1-s))/2\) for \(p=\pm1\).
If \(h_p\) is nonconstant up to null sets, then **for each sign**
\[
 \int_{\min x_i>1/t,\ (-1)^k=p}(\pm Th)_+\,d\mu\asymp_h G(t).       \tag{1}
\]
This still holds after excluding any fixed number of initial lengths.
If constant, the transform vanishes on that parity by complement pairing.
In particular the lower-half indicator has both signs of this order on
odd composites and vanishes at even lengths. This strengthens the
\(t^{1/19}\) lower estimate of [003](r31_haarjump.md).

## The last interval needs only a square integral

By linearity it suffices for the upper bound to treat a single interior
jump. Put \(J=\lfloor\log_2 t\rfloor,\ D=2^{-J}\). Use a fixed
smooth cutoff around the jump, then split the neighbourhood into smooth
annuli of dyadic radii down to D, and a last piece of radius D containing
the jump. For example, telescope rescalings of a fixed cutoff equal to
one on the inner half and zero outside the unit interval. The exterior
profile has bounded absolute integral by [006](r31_cornerband.md).
At radius \(2^{-j}\), the smooth part costs
\(O_h(2^{j\beta_*}/(1+j)^{3/2})\) by [009, (1)](r31_cuspscale.md).
Their sum is \(O_h(G(t))\) by geometric growth.

In fact, if \(g=s(1-s)q\) where q is any square-integrable function
supported on an interior interval of radius D, then
\[
 \int_{\min x_i>1/t}|Tg|\,d\mu\ll D^{-1/2}\|q\|_2 G(t).           \tag{2}
\]
This suffices on the last piece since \(\|q\|_2=O_h(\sqrt D)\).
The implied constant in (2) is independent of interval location.

Here is the modification to [009](r31_cuspscale.md). After marking one
share inside the subset and one outside, enlarge the domain of u as
there and retain \(1/t<x_i<1\) on the r unmarked shares. Retain the
hit condition for the first square. With the same deficit a through
J bins and \(B=1+a+(r-J)_+\), take constant weight \(c=2/\rho\)
per share. The intensity \(\rho\,dx/x\) on \((1/t,1)\) has total
\(\rho\log t\in[J,J+1)\). Its first J bins are still unit bins.
The same first-maximum deletion in 009 gives
\[
 A\ll(c/\rho)^r t^\rho 2^{-a} B^2/(1+J)^{3/2}.
\]
For the second square take Plancherel in u **without frequency bands**.
At every real frequency the intensity
\(\rho(1-\cos(\xi x))dx/x\) has partial mass at most \(j+4\)
through bin j and total at most \(\rho\log t+4\). This follows
by integration by parts from phase one as in 009. Padding to time
\(\rho\log t+8\) gives the same walk estimate, uniformly at all
frequencies. The second square therefore costs at most
\(O(\|q\|_2^2 t^\rho B^2/(1+J)^{3/2})\).
Summing the roots as in 009 gives (2), since
\(t^\rho(\sqrt2/\rho)^J\asymp D^{-1/2}t^{\beta_*}\).

## Cross exactly one boundary

For a quantitative lower bound let a reflection-closed set of K potential
knots lie in \([\eta,1-\eta]\), with pairwise separation at least
\(4/t\). Put \(d=1/t, R=2^{11}K\). Suppose \(\eta t\ge2^{25}K\).
For each representative \(\tau\le1/2\) of a reflection pair define
\[
 J_\tau(h)=\Delta h(\tau)-p\Delta h(1-\tau),
\]
where jumps are right minus left limits. Drop the identically zero
coordinate at half for p positive.

For each remaining coordinate and each sign there is a disjoint
symmetric cell with \(Th=\pm J_\tau(h)\) simultaneously for every
step on this grid. Each cell is on the desired parity, with all shares
above d and mass at least
\[
 B_t=2^{-7}\left(\frac{\eta}{2^{23}K}\right)^{1+\beta_*}G(t).       \tag{3}
\]

Take n maximal of parity \((-1)^{n+3}=p\) such that
\(Rd2^n\le\eta/1024\). Sample n log-uniform original shares
in n bins starting at Rd, keeping the good bin event of probability
at least \(1/(2n)\) from [the tree proof](r30_treecap.md).
The sum of the original shares is at most \(\eta/16\).
Take a further toggle share \(2d\le y\le3d\) with logarithmic measure
and let A,B be the two remaining large shares, both above \(\eta/2\).
For any subset S of the originals, set
\[
 A+x_S=\tau-\theta d,\quad 1/2\le\theta\le1,
 \qquad A+B=1-y-\sum_i x_i.
\]
The toggle interval crosses exactly the chosen knot. The other large
orientation gives the reflected crossing by complementation.
If \(s=(-1)^{1+|S|}\), the two pairs together contribute
\(-s J_\tau(h)\). Choose the parity of S to get either sign.
Pairs with both or neither large share miss the entire grid.

For every different original subset in the A orientation, reject if
its toggle hits any knot. After conditioning on bin labels, y and
theta, the highest changed bin j gives a variable of coefficient
plus or minus one, with density at most \(4/(Rd2^j)\).
There are at most \(2^{j-S_j}\) such competitors with highest change
j, where \(S_j\) is j minus the count through that bin.
Since \(\sum2^{-S_j}\le64\), rejection costs at most
\(4\cdot3\cdot64 K/R=3/8\). Reflection covers B automatically.
Other than the isolated two complementary crossings all toggle pairs
cancel. Knot ties may be discarded as null sets.

For counting, label A by the first large index. At fixed placements
the planted knot and S are then unique. Closing under permutations
retains disjointness by the prescribed functional on the step space
(the distinct nonzero signed coordinates are different functionals).
Using \(1/(AB)\ge4\), placement divisor \(2n!\), A interval
length \(d/2\), toggle log length above 1/3, \(2^{n-1}\) choices
of S and retention at least \(1/(4n)\), each mass exceeds
\[
 \frac{d\,2^n(n\log2)^n}{32n\,n!}
 \ge 2^{-7}d\,2^{(1+\beta_*)n}n^{-3/2}.
\]
Here \(n!\le e\sqrt n(n/e)^n\) as in the tree proof.
Use \(2^n>\eta t/(2^{23}K)\) and \(n\le\log_2 t\) to obtain (3).
This proves (1) for a fixed family since some coordinate is nonzero
and n tends to infinity.

## Quantitative repair on the rough sector

Any functional \(\sum_\tau b_\tau J_\tau\) can be produced by a
**nonnegative addition** on this one length of height at most
\(\|b\|_\infty/B_t\). On the cell with matching sign add
\(|b_\tau|\) divided by its mass. Disjointness avoids a sum of heights.
For a fixed grid and a fixed nonzero functional this order \(1/G(t)\)
is necessary even allowing signed changes, by (1) tested on a step
where the functional is nonzero.

For example delete the prime on the odd sector. Its response
\(h(0)-h(1)=-\sum\Delta h\) is a combination with coefficients
-1 off half and -1/2 at half. Restoring this functional on the stated
cells exactly matches every step average on the grid, with prime value
zero and density at most \(1+1/B_t\) elsewhere. This is a finite grid
on a rough sector, with the reference unchanged on even lengths. It
imposes no other constraints. In particular the separate smooth rows
of [003](r31_haarjump.md) are not asserted here.

RoughHaar.lean checks the finite algebra and constants. The Python
replay also enumerates 108 parity checks at sample rational lists.
The red case halves R, losing the rejection bound. Fourier analysis,
bin probabilities and simplex volumes are paper arguments. No result
about the arithmetic distribution of shifted primes is assumed or proved.
