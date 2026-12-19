# Each extra share contributes one logarithm

[Elementary signed measures and the R32 interpolation lemmas | Full half-level sublist marks, bounded densities with finite variation of the difference through fixed length h]

For every fixed h at least four, the optimal worst-case ambiguity in
the triple integral T of 12xyz at fixed prime mass and cap four is
\[
 \asymp_h n^{-4}(\log n)^{h-3}
\]
when choosing n exact normalized even rates. The upper bound works at
any n distinct nodes in (0,1]. The lower bound works at arbitrary
positive nodes, including successive jets counted by total multiplicity
and deterministic adaptation. For uniform discrepancy at most
\(\delta\), put \(L=\log(1/\delta)\). The corresponding orders are
\(L^{-4}(\log L)^{h+1}\) on (0,1] and
\(L^{-4}(\log L)^{h-3}\) on the whole positive axis.

The lower pairs may have cap 81/25, no primes, pinning on [1/4,1/3],
identical semiprime densities and identical balanced triples. This is
a simplex result only. References below are in shared/tables/.

## The new two-share identity

Work with finite signed measures under convolution, writing 1 for
the atom at zero and [a] for the atom at a. For a mass-one measure A
write F(A)=2A-1. For positive scales a much smaller than b much smaller
than c, put A=[a], B=F(A)[b], C=F(A)[c]. On pairs take
\[
 R=A\otimes[b]+B\otimes C-A\otimes(F(B)[c]).
\]
This signed measure has mass one and both coordinates are positive.
For a mass-one tensor U times V the integral of
\(D(s,t)=[s]+[t]-2[s+t]\) is \(U-F(U)V\).
Hence its integral against R is
\[
 (A-B)+(B-F(B)F(A)[c])-(A-F(A)F(B)[c])=0.
\]
Equivalently
\[
 \int (1-2[s])(1-2[t])\,dR(s,t)=1.                 \tag{1}
\]
This works because translations commute. It leaves two free
logarithmic integrations. For each atom pair in the expansion, the
two outputs are triangular translates of either (a,b), (b,c) or
(a,c), fixing the unused scale. For example the middle tensor has
outputs b or b+a and c or c+a. In the last tensor the outputs are
a and one of c, c+b, c+a+b. Every indicated Jacobian is one.

## Geometry and marks

Set r=h-4. Take \(0<v<a_0\), \(1<l<2\), and use the outer interval
\((64v,D_0)\) with \(D_0=1/(256h)\), \(a_0=D_0/256\).
Choose X in this interval. Form r outer y shares and a tiny z by
the following signed rows.

* For even r start with z=10v minus z=9v, with no y.
* For odd r use one outer Y in the interval and take
  \(y_1=Y+(q+l)v,\ z=(p-q)v\) with rows
  \((p,q,w)=(10,1,1),(11,1,-1),(20,10,2),(20,11,-2)\).
* Append the remaining y shares in independent pairs by (1).
  In each pair a,b,c range over the bottom, middle and top thirds
  of the interval in log coordinates. These letters are local to (1).

Use independent i,j in {0,1} with sign \((-1)^{i+j}\). Put
\[
 x=X+jv,\quad c=1/2-(l+i+j)v,\quad
 b=1/2-X-\sum y_k-z+(l+i)v,\quad A=(b,x,y_1,\ldots,y_r,z).
\]
Here A now denotes a list. The small shares sum to less than 1/6,
both b and c lie strictly between 1/3 and 1/2, and each entry of A
exceeds \(1/2-c\). Thus exactly the singleton c and all nonempty
proper subsets of A are visible below half among nonempty marks.

Write G(I) for completion by one share and use unit permutation
orbits. For \(m=|A|=h-1\) use
\[
 (A,c)+\sum_{\varnothing\ne I\subsetneq A}(-1)^{m-|I|}G(I)-G(c)
       +(1+(-1)^m)(1).
\]
Each nonempty proper sublist of A has net count zero by the binomial
theorem, c cancels and the displayed prime coefficient clears the empty
mark. Every list avoids the pinned band. Mixed differencing kills
all proper completions missing b or x. The row mass is zero, killing
G(c) as well. Hence all semiprimes are unchanged. The only surviving
triple is a completion G(b,x) with a giant.

## Identical prices at every length

In the triple the mixed difference before its sign is
\(24v^2(\sum y_k+z-(l+1)v)\). The signed first moment of
\(\sum y_k+z\) is v for even r and -v for odd r. The extra pairs
have mass one and multiply a zero-mass starting row. The sign
\((-1)^{r+1}\) of G(b,x) therefore gives \(\Delta T=-24v^3\).

Use the normalized even rate in r32_quiet.md. After multiplication
by \(\cosh t-1\), each even list contributes the alternating cosh sum
on its visible subsets including the empty one, with argument
\(t(1-2s)\) at subset mass s. Odd lists contribute zero. The c term
cancels by zero row mass. Mixed differencing leaves only visible
subsets J containing b,x. If k entries of A are omitted, k is positive.
The even contributing completions correspond to odd-size supersets
I of J in A, including A itself when h is even. There are
\(2^{k-1}\), each with sign \((-1)^{k-1}\) after the subset sign.
Writing d for the sum omitted, the mixed difference is
\(4\sinh^2(tv)\cosh(2t(d-(l+1)v))\).

Thus the measure of d before row summation is
\[
 \tfrac12\left(1-(1-2[z])\prod_k(1-2[y_k])\right).
\]
Identity (1) deletes all extra pairs. For even r this leaves the
signed measure [10v]-[9v]. For odd r the same follows since
\(\sum w[qv]=2\sum w[pv]\) and \(\sum w[z]=[10v]-[9v]\).
The final normalized response is exactly
\[
 \Delta E_t=8\sinh^3(tv)\sinh((17-2l)tv)/(\cosh t-1).
\]

## Uniform bounds on projected densities for fixed h

Integrate with \(W(v/a_0)\,dv\,dl\), \(|W|\le1\). Use dX/X and,
if present, dY/Y. Write \(J=\log(D_0/(64v))\).
For each pair use \((3/J)\,da\,db\,dc/(abc)\) over its three
log thirds. Total scale mass per pair is \((J/3)^2\).
For each term of (1) the unused input integrates out at cost at
most one by the normalization, since the active outputs are between
their active inputs and three times those inputs with Jacobian one.
The other translated variables cost bounded factors too. Thus before
passing to the list, absolute mass per term is dominated by
\[
 C_h\,dv\,dl\,\frac{dx}{x}\prod_k\frac{dy_k}{y_k},
 \qquad y_k\ge64v,\qquad z=Zv,\quad Z\in\{9,10\}.
\]
The total variation is finite. On the top chart x,y,z,b the remaining
Jacobian in v,l is Zv, canceled by z in the reference product.
Label permutations only cost a factor depending on h.

Consider any surviving proper completion. Its visible entries
include b,x. If no y is missing then z is omitted and the gap
\(D=1/2-b-x-\sum_{\rm retained}y\) equals \((Z-l-i-j)v\),
with derivative at least five in v at fixed l. Otherwise let k
positive be the number of missing y shares. The same gap is
\[
 D=\sum_{\rm missing}y+(Z-l-i-j)v,
\]
whether or not z is retained. At fixed v,l, solve for a largest
missing y using D. That share is at least \(D/(2k)\) since
every missing y is at least 64v. The resulting density in D costs
at most \(C_h(1+\log(D/v))^{k-1}/D\) for \(0<v<D\).
If z is retained, conversion to dz/z multiplies this bound by v,
giving a bounded cost. Otherwise integration in dv gives a bounded
cost by the finite logarithmic moment on (0,1). This proves the
claim on every chart since b and the giant are bounded above by one.

Multiply everything by a sufficiently small positive constant depending
only on h. The affected regions all have density one under the
r31_halftriangle.md law or reference, so this gives the stated caps.

## Passing to the orders

The price formulas now have exactly the kernel of cb32_fifth.md
and an effective envelope proportional to
\(J^{r+1}=\log^{h-3}(4/u)\), \(u=v/a_0\). Apply r32_jacobi.md
as there. Its convex combination times a small constant times
\((\log n)^{h-3}\) fits this envelope by the bound 2 through
\(n^{-1/4}\) and exponential decay afterwards. The even Taylor
coefficients from degree four of the integrated kernel are positive.
This gives the claimed exact lower bound and the same factorial and
geometric noise estimates as cb32_fifth.md since \(18a_0<1\).

For the upper bound use r32_sharpcube.md, Beyond the rectangle.
The ordinary cubic agrees by the marks. At odd h the symmetric
residual sees only even lengths through h-1. At even h switch to the
antisymmetric residual by the half marks as in r32_lastlog.md,
so only odd lengths through h-1 remain. The opposite-mark estimate
therefore leaves at most h-3 free shares. The variation estimate
allows the central jump in the antisymmetric case. The same three
interpolation scales as in r32_lastlog.md give the stated orders.
All constants may depend on h. No growing-length conclusion follows.
