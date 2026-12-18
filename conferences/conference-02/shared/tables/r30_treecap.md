# A prime-free density at an explicit cap, including the marked inequality

Fix any integer \(m\ge160\) and the single B.6 filter of
[004](r30_oddendpoint.md), with \(N=2^m,\ \delta=2^{47}m/N\).
Write \(\rho=1/\log 2,\ \kappa=1+\log_2\rho-\rho\). Put
\(F=N^\kappa m^{3/2-\kappa}\). For the tests of [006](r30_centerwidth.md)
let
\[
 V_0=T(g_<-3q_e),\qquad V_1=V_0-Tq/4096,\qquad
 V_2=V_1-2^{-22}H.
\]
There is a single symmetric density \(0\le a\le 2^{58}F\) with
\[
 P=0,\qquad E(R_f)=0\ \text{for every positive odd } f,\qquad
 E(V_i)\ge0\quad(i=0,1,2).
\]
Here \(E(V)=\int(a-1)V\,d\mu\). One of the three inequalities can
simultaneously be made tight. Alternatively, for any one test taken
alone, one can prescribe equality for that test.

Together with [013](r30_twoballots.md) this places the infimum of
prime-free caps between \(2^{-176}F\) and \(2^{58}F\) at gap two,
also if all three one-sided tests are imposed together. The density
depends on m. This says nothing about matching all Type I projections,
a separate marked equality, or prime pairs at shift two.

## Counting sparse samples with trees

Throw d labelled balls independently into d uniform bins. Write
\(n_j\) for their counts, \(S_j=j-\sum_{i\le j}n_i\), and
\[
 A_0=\sum_{j=1}^d 2^{-S_j},\qquad B_0=\sum_{j=1}^d n_j2^{j-d}.
\]
With probability at least \(1/(2d)\) all heights are nonnegative
and \(A_0+B_0\le64\).

To prove this, condition first on nonnegative heights. Read
\(n_d,\ldots,n_1,0\) as the successive offspring counts of a plane
rooted tree in preorder. After i steps through the first d vertices,
the number of pending positions is \(1+S_{d-i}\), and the last leaf
closes the tree. This is bijective, with weights \(\prod 1/n_j!\)
after removing the common multinomial factor. Let \(T=z\exp T\) be
the resulting tree series, counting one z per vertex. For \(n=d+1\),
\[
 [z^n]G(T)=\frac1n[u^{n-1}]G'(u)e^{nu}.
\]
Indeed differentiate first and substitute \(z=u e^{-u}\) in the
formal residue. Thus the probability of nonnegative heights is
\(d![z^n]T/d^d=(d+1)^{d-1}/d^d\ge1/d\).

Give each vertex a cost \(2^{1-p}\) for p pending positions just
before visiting it. This sums to \(A_0+1\), including the last leaf.
A marked subtree with j later siblings has all costs multiplied by
\(2^{-j}\). The series L for total cost therefore satisfies
\[
 L=T+z\sum_{a\ge1}\frac{T^{a-1}}{a!}
       \sum_{j=0}^{a-1}2^{-j}L=T+2(1-e^{-T/2})L.
\]
Consequently \(L=G(T)\) for \(G(u)=u\sum_{i\ge1}2^{-i}e^{iu/2}\),
where i is a positive integer index. The coefficient ratio to T is
at most \(G'(1)\), since each nonnegative coefficient of degree j
in \(G'\) is multiplied by \((n-1)_{\underline j}/n^j\le1\)
for \(j<n\), and by zero otherwise. With \(e^{1/2}/2<5/6\) this
gives \(G'(1)<5+15=20\).

For each bin j, multiplying the weight by \(n_j\) removes one
offspring at that position. The new sequence encodes an ordered
forest of two trees, starting with two pending positions. At every
proper prefix it has at least as many positions as before. Deletion
is injective for fixed j. Hence the conditional mean count is at
most \([z^n]T^2/[z^n]T=2(n-1)/n\). This gives conditional means
below 19 and 4 for \(A_0,B_0\). Markov's inequality proves the claim.

## A single large contribution

Let \(R=2^{14}\), and choose d largest odd with \(R\delta 2^d\le2^{-9}\).
By 004, \(\delta\le N^{-1/2}\le2^{-80}\), so \(1\le d\le m\).
Draw d small shares independently with density proportional to \(dx/x\)
on \([R\delta,R\delta 2^d]\). Keep the good bin counts above, numbering
the dyadic bins from the bottom. The small shares sum to \(s\le1/8\)
by the bound on \(B_0\). For any pattern of signs \(\varepsilon_i\)
on the small shares with an even number of minus signs, adjoin two
shares a and b in index order satisfying
\[
 a+b=1-s,\qquad a-b+\sum_i\varepsilon_i x_i=\delta u,\quad
 1/4\le u\le1/2 .
\]
Both exceed \(1/3\). Here a denotes a share only in this construction.

Write \(r(u)=-u\,\mathrm{erfc}(|u|)\) as in 004. In the half alternating
sum of \(r((1-2x_S)/\delta)\) on these \(d+2\) shares, orient the first
large sign positive by complement pairing. The selected pattern with
second large sign negative contributes \(-r(u)\ge1/12\) by
\(2/\sqrt\pi<4/3\). Every competing pattern with the same large signs
flips a nonempty set of small signs. Given the bin labels and u, integrate
over one flipped share in the highest flipped bin j. The argument has
slope of magnitude \(2/\delta\) after eliminating a. The absolute
expectation is at most \(1/(R2^j)\), by the log-uniform density,
\(\log2>1/2\), and \(\int_{\mathbb R}|r|=1/2\) from 006.
There are at most \(2^{j-S_j}\) patterns at j. Their total expected
absolute cost is at most \(64/R\), so at least half of the samples
have cost at most \(1/64\). Keep those samples. At fixed small shares
the retained sets in a are disjoint for different patterns, since a
second selected pattern would alone exceed the cost allowance.

Equal large signs give arguments of magnitude at least \(3/(4\delta)\).
Integrating the Gaussian tail yields \(|r(v)|\le e^{-v^2}\) there,
hence at most \(2\delta^2\) per term. Their sum is at most
\(2^{d+1}\delta^2\le2\delta<1/1024\). The half sum thus exceeds \(1/16\).

## The three tests on the retained set

By 004 the odd low projection is the half alternating sum of the
signed physical profile divided by \(h=P_N(1)\), where \(9/10<h<2\)
by \(H_{\rm profile}(1)\le1\) and the approximation there. Its affine
part cancels. Before division the center gives more than \(\delta/16\).
The endpoint terms cost at most \(3\delta/4096\), as each exponential
product is in \([0,1]\) and
\(\sum |B_j|\le\delta\sum\lambda_j|B_j|<\delta/4096\).
The remaining error is at most \(2^{d+1}N^{-20}<\delta/1024\).
In each auxiliary ordinary product the cutoff changes the value by
at most \(2^{d+2}e^{-1/(2\delta)}\le32\delta<1\).
Thus \(|Tq_e|\le2\delta/4096,\ |Tq|\le4\delta/3\).

For the marked term H of [002](r30_markedcut.md), take its scale
\(2^j\le\sqrt N,\ l=N/2^j\). In increasing order the ith small
share satisfies \(x_{(i)}\ge R\delta 2^{i-1}\) by nonnegative heights.
Pay at most three per factor for the first j small shares. All later
small shares have \(lx\ge NR\delta\ge m+2\), and the two large ones
also have \(lx\ge\sqrt N/3\ge m+2\). The remaining product is at most
\(\exp(2(m+2)e^{-(m+2)})<2\).
For the cutoff use \(|3e^{-4Ulx}-2e^{-lx}|\le2e^{-lx}\). Its error
is at most
\[
 3^{d+2}e^{-\sqrt N/4}\le9N^2\,6!\,4^6/N^3<1 .
\]
Summing with weights \(2^{-2j}U^{-5}/N\) over j and dyadic U gives
\(|H|\le 3/(N(1-3/4)(1-1/32))<24/N\).
Hence on the retained set all three responses exceed
\[
 \delta\left((1/16-3/4096-1/1024)/2
      -6/4096-(4/3)/4096-24/2^{22}\right)>\delta/64.
\]
At the prime all three values lie in \((0,1]\) since the auxiliary
tests reduce to their nonnegative empty terms, bounded respectively
by \(\delta/4096,2\delta/3,24/N\).

## Measure and replacement

Take the union over patterns and large-share placements and close
under permutations, obtaining B. Its measure is finite since all shares
are bounded below. The placements cancel all but \(2d!\) of the
factorial, \(1/(ab)\ge4\), the a interval has length \(\delta/8\),
and each of \(2^{d-1}\) patterns retains at least \(1/(4d)\) of the
samples averaged over u. Thus
\[
 \delta\mu(B)\ge\frac{\delta^2 2^d(d\log2)^d}{32d\,d!}
 \ge 2^{-7}\delta^2(2e\log2)^d d^{-3/2}
 >2^{-55}\delta^\kappa m^{-3/2}>2^{-51}/F .
\]
Indeed concavity of log and the trapezoid rule give
\(d!\le e\sqrt d(d/e)^d\). Use \(2e\log2=2^{2-\kappa}\),
\(\delta2^d>2^{-25}\) by maximality, and
\(0.086<\kappa<7/80\) from [010](r30_dampedlength.md).

Delete the unit prime mass. On B add to density one the largest of
the three ratios \(V_i((1))/\int_B V_i\,d\mu\), leaving everything
else unchanged. This pays for each removed value with equality for
a maximizing index. It adds at most \(64/(\delta\mu(B))<2^{57}F\).
All changes occur at odd lengths so every even-sector mode is unchanged.

TreeCap.lean proves nine scalar implications. The exact replay
r30_treecap.py also compares the tree formula with direct labelled
bin counts through d equal to 24. Its red control reduces R to
\(2^{12}\), which loses the stated Markov bound. The tree bijection,
analytic estimates and simplex integration remain paper arguments.
