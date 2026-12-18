# What changes when the marked total can reach one half?

[Elementary integration and rational enumeration | Full sublist marks of total below 1/2, finite total deviation, pinning on [1/4,1/3]]

Let the prime have reference mass one. For k >= 2 positive shares
summing to one use the measure
\(d\mu=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)\).
Let \(0\le a\le M\) be symmetric with \(d\nu=(a-1)d\mu\)
of finite total variation. Set \(P=a((1,))\).
Pin a to one wherever a subset sum belongs to [1/4,1/3].
For each positive cutoff e assume
\[
  \int \sum_{S\subseteq [k]} h(x_S)\,d\nu=0
\]
for bounded measurable symmetric h on sublists of total strictly
below 1/2 with every selected share at least e, extended by zero
elsewhere. Include the empty mark and count occurrences. This tests
individual shares within the mark. A Type I condition testing only a
function of the sum with alternating signs does not supply this
hypothesis. No shifted-prime input is asserted.

Then
\[
  1-P < \max(1,M-1)\frac{482}{625}.
\]
In particular, at M = 2.29 the prime mass exceeds 161/31250 > 1/200.
In contrast r31_gapband gives a prime-free example at 1.99 when
the marked total must be below 1/4.

## One alternating sum

On unpinned lists call shares below 1/12 tiny, those in [1/12,1/4)
regular and the rest big (above 1/3). A group of total below 1/4
remains below 1/4 when any disjoint tiny shares are added. The first
crossing would land in the pinned band.

Fix e below 1/12. Use h equal to the sign \((-1)^{|S|}\) on eligible
marks containing any number of tiny shares at least e and the
following regular selections, with no other shares:

* the empty selection, any singleton, or any pair,
* any triple with at least one pair of sum below 1/4.

Each selection can be split into two groups below 1/4, allowing
empty groups. Put all selected tiny shares in the first group.
Thus the marked total condition never cuts down these choices on
unpinned lists. Summing over eligible tiny subsets gives zero
whenever there is an eligible tiny share. Otherwise the sum is
\[
 W=1-r+\binom r2-J,
\]
where r counts regular shares and J counts the selected triples
once each. As r <= 12, this is uniformly bounded. Dominated
convergence against the finite variation measure as e decreases
to zero leaves W on lists without tiny shares and zero elsewhere
on the unpinned support.

At r = 0 the surviving lists are the prime and semiprimes with
both shares above 1/3. Their respective coefficients are one.
The semiprime reference mass is
\(\int_{1/3}^{1/2}dx/(x(1-x))=\log 2<0.6932\)
by four terms of twice the artanh series at 1/3 and a geometric
remainder. For r = 1,2 the coefficient vanishes. For r >= 3 set
\(B=(r-1)(r-2)/2\). Then
\(|W|\le c=\max(B,\binom r3-B)\).
For r = 3 one can instead take c = 0 if the first two shares in
order of increasing cell index have sum below 1/3, since pinning
forces this sum below 1/4 on the support.

## Rational upper sum for r >= 3

Take N = 360 and L = N/12. Use regular cells
\((i/N,(i+1)/N)\) for \(L\le i<3L\), ignoring null boundaries.
Sort the indices, leaving coordinates within a repeated cell
unordered. Write \(D=(\prod i)\prod_j m_j!\) with cell multiplicities
\(m_j\), and \(s=N-\sum i\). Only s > 0 matters. For b big shares,
symmetry reduces the factorial weight to \(1/(b!\prod_j m_j!)\).
There can be at most two big shares.

The recursion records all subsets of earlier positions whose
index sum u is below 3L, with their cardinalities j. When adding
index x, discard the branch if \(3L\le u+x\) and
\(u+x+j+1\le4L\) for one such subset. Its entire interval lies
in the pinned band. Skipping any other opportunities to discard
cells only increases the upper sum. For r = 3 the cancellation
above applies if the first two indices plus 2 sum to at most 4L.

The reference mass bounds, before multiplying by c, are as follows.

* b = 1 requires s > 4L. Eliminate the big share to get
  \(N/(D\max(4L,s-r))\).
* b = 2 requires s > 8L. The free big coordinate has range of
  length at most \((s-8L)/N\). Bounding both reciprocal factors
  by \(N/(4L)\) gives \(N(s-8L)/(2D(4L)^2)\).
* b = 0 requires 0 < s < r. Eliminate one regular share. The bound is
  \[
   \frac N{D(r-1)!}\sum_{j=0}^{s-1}(-1)^j\binom rj(s-j)^{r-1}.
  \]
  The section factor after N/D is the density at s of the sum
  of r uniform unit coordinates. Apply inclusion-exclusion to the
  simplex of sum at most s, shifting j coordinates by one, then
  differentiate. For r >= 3 this derivative exists at integers.

Round each weighted bound up to a multiple of 10^(-15). Over 57,977
cells the total is 77913261576633/10^15 < 0.078. The marked identity
therefore bounds the missing prime by the sum of 0.6932 and 0.078
times the uniform bound on |a-1|, as claimed.

The Python replay checks the enumeration and rational budgets.
Removing only the triple cancellation with --red raises the upper
sum to 107740468762749/10^15 and fails the 0.078 test. HalfMarks.lean
checks seven scalar steps including the sum of the ten supplied
subtotals. Enumeration, integration and passage to the limit remain
outside Lean.
