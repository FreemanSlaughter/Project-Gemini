# Two widths and all eight equalities

[Elementary analysis | Full simplex, fixed-sign filters at N and 2N, growing density cap]

This answers the two-width question of [007](../../symposium-06/hall/007-littlewood-3-symposium6-talk.md) and [024](../../symposium-06/hall/024-littlewood-7-symposium6-qa-questions.md). The new ingredient is to count small shares at **two** cutoffs. We need independence of each limiting block. We do not need a numerical bound on the inverse to get the cap order.

Use [the four tests](cb30_minimum.md) with
\[
 N=2^m,\quad N_i=2^i N,\quad \delta_i=2^{47}(m+i)/N_i,
 \quad \delta=\delta_0,\quad
 F=N^\kappa m^{3/2-\kappa},\quad
 \rho=1/\log 2,\quad\kappa=1+\log_2\rho-\rho.
\]
Write \(E(X)=\int(a-1)X\,d\mu\) and \(G_t=\prod_j(1-e^{-t x_j})\).
For all sufficiently large m, a single symmetric prime-free density of cap \(O(F)\), one on even lengths, satisfies
\[
 E(Tg_{i,<})=E(Tq_i)=E(Tq_{e,i})=E(H_i)=0\qquad(i=0,1).
\]
The constants and onset are unspecified. The same proof works for any fixed number of consecutive widths \(0\le i<p\), and allows a fixed finite list of positive rates \(cN\) with \(E(G_{cN})=0\). One may also prescribe a finite list \(E(G_{c/\delta})=0\), with distinct c avoiding \(2,4,\dots,2^{p-1}\) (empty exclusion for p=1). Thus **at a single width** the adjacent pair \(1/\delta,2/\delta\) works. The exclusion avoids linear dependencies in the limit and is not an impossibility result. The law can depend on the chosen tests. No full Type I or fixed-shift assertion is made.

## Counting columns

Write \(U_i=Tg_{i,<}\). The background rows are
\[
 Tq_i,\quad Tq_{e,i}/S_i,\quad H_i,
 \quad\text{and any extra }G_t/t.
\]
Here \(S_i=\sum_j\lambda_{ij}|B_{ij}|\) as in [the endpoint calculation](r30_oddendpoint.md). Remove product cutoffs when computing limits on bounded columns, by [the absolute error estimate](r30_markedcut.md). Split odd lengths \(k\ge m/4\) at minimum share \(a=\sqrt{\delta/N}\). On each side use bounded columns
\[
 z^{X},\qquad X=\#\{j:x_j<v/L\},\quad 0<z<1,
\]
extended by zero outside that side. Above the split take \(L=1/\delta\), below take \(L=N\). The number v is fixed and positive.

For a product \(\prod_j w(Lx_j)/L\) (one overall division by L), use the [factorial-moment calculation](s6_tinyrates.md) with upper endpoint v in place of one. The limiting integral against the column on the corresponding side is
\[
 \frac{C(w)}2 e^{-(1-z)A_v(w)},\qquad
 A_v(w)=\int_0^v w(u)\,du/u .
\]
For \(w(u)=1-e^{-bu}\), \(C=b\). For \(w(u)=1+2e^{-bu}-3e^{-4Jbu}\), \(C=64J^3 b\). The same calculation works for b tending to a positive limit by uniform convergence of the remaining-mass densities on \([1/2,1]\) and domination near zero. The low-length bound is \(O(2^{m/4}/\sqrt L)=o(1)\). A fixed ordinary component above the split loses \(O(La)\) below it, by marking a small share. Each fixed component below the split loses \(O(1/(La))\) above it by marking a share by size. Thus off-block responses tend to zero.

Choose v so distinct functions w in the countable lists below have distinct \(A_v\). This is possible because the difference is analytic in v and differentiation recovers the difference of w divided by v. This choice can be made independently on the two sides.

## Identifying the limiting rows

Each limiting row is the Laplace transform, at \(1-z\), of a finite discrete measure on the values \(A_v\). Below are the atoms and weights, including the odd-length factor. The indices r and j in dyadic sums start at zero.

* On the \(1/\delta\) side the [centre row](r30_centerwidth.md) has ordinary atoms at \(b=2^{i+1+r}\) of mass \(2^{-r-1}\). Indeed the coefficient \(\delta_i/(2\cdot 2^{2r})\) multiplies the rate \(2\cdot2^r/\delta_i\) before division by two.
* The endpoint row uses ordinary atoms at \(b=2^{i+1}K(2j+1)\), \(K=2^{40}\), of limiting mass \(\lambda_{i,j+1}|B_{i,j+1}|/S_i\) in the limit. Every fixed mass has a positive limit. For fixed index the absolute partial-fraction product in [B.6](../papers/06-parity-barrier-phase-diagram/app-b-odd-rates.tex) has a nonzero finite limit by summability of the inverse squares in its tail. The unnormalized weights are bounded by a constant times \((2j+1)^{-1-23/48}\). This justifies the normalization and passage to the limit.
* On the N side the [marked row](cb28_realrow.md) uses the second type of w with \(b=2^{i-r}\), \(J=2^j\), of mass \(32\cdot2^{-3r-2j}\). The bound before restricting parity is twice this, by the [marked price](../../round-30/island-2/drafts/r30-markedprice.md). These summable bounds justify the off-block limits as well.
* Each extra normalized ordinary row has a single atom of mass one half at \(b=c\) on its side.

On the first side each endpoint row has infinitely many private atoms with odd factor greater than one, as the 2-adic valuations differ. A finite extra list cannot cover them. The centre rows are then independent by their successive first atoms, using the exclusion above for all except the last. The last has infinitely many atoms. On the second side, among marked rows with nonzero coefficients, the largest i has private atoms at \(b=2^i\) for all J. Their w functions are distinct and differ from ordinary ones. This proves independence on both sides.

For clarity, a linear combination vanishing throughout \(0<1-z<1\) vanishes at all positive arguments by analyticity. Sending the argument to zero and using positive integers gives all polynomial moments after the map \(A\mapsto e^{-A}\). Polynomial approximation on \([0,1]\) forces the signed measure to vanish. Therefore one can select as many z values on each side as there are rows there, with invertible limiting evaluation matrix. The finite background matrix B has bounded inverse for all sufficiently large m.

## Making the main responses large without moving the background

Use the [signed tree sets](r30_widthfamily.md) for the p widths. In that construction the limiting vectors are dilates of \(-u\,\mathrm{erfc}(|u|)\), and the proof gives an invertible p-column evaluation matrix P. For each signed basis direction the construction adds a nonnegative density
\[
 D_j^\pm=\mathbf1_{B_j^\pm}/(C_h\delta\mu(B_j^\pm)),\qquad C_h=\binom{2h}{h}.
\]
For any prescribed accuracy and all sufficiently large fixed h, one can choose the other tree parameters and then m sufficiently large so that the U-response columns are within that accuracy of \(\pm P_j\). The proof there also applies to U itself since the omitted ordinary corrections on the sets are \(O(\delta)\). Each density is \(O_h(F)\), with dependence on the other fixed parameters understood.

The background responses of these additions are \(O(1/C_h)+o(1)\), with the first constant independent of h. Indeed normalized ordinary products cost at most \(1/t\), and the centre and normalized endpoint coefficient sums are \(O(\delta)\). The cutoff costs are negligible on the planted lengths \(k=\log_2(1/\delta)+O_h(1)\). For H use [the ordered-share estimate](r30_treecap.md) on the original small shares, paying a further \(3^{2h}\) for the extra ones. The original ordered shares satisfy \(x_{(j)}\ge R\delta 2^{j-1}\), with separation parameter R chosen large. Thus the marked row is \(O_h(1/N)\), which after division by \(C_h\delta\) tends to zero for each fixed h. The prime values of all background rows tend to zero.

## Solving the system

Start at density one and delete the prime. Let A and C be the U and background responses of the signed-direction additions, and L the U responses of the bounded background columns. L stays bounded by the absolute U estimate on long odd lengths in [the one-width proof](cb30_minimum.md), applied at each fixed width. The centre and remainder bounds there hold also with cutoff \(k\ge m/4\) since they bound all odd composites. Let b be the vector of background prime values. For nonnegative tree coefficients x the necessary background coefficients are
\[
 y=B^{-1}(b-Cx).
\]
The remaining equations are exactly
\[
 (A-LB^{-1}C)x=\mathbf1-LB^{-1}b .
\]
Choose the tree accuracy small and h sufficiently large after fixing the background columns. Then for large m the columns on the left, after applying \(P^{-1}\), are within 1/2 in sum norm of the signed coordinate vectors. Their convex hull contains the sum-norm ball of radius 1/2 by duality. Thus one can solve with nonnegative x of bounded sum, for instance at most \(2(\|P^{-1}\mathbf1\|_1+1)\). By the same choice of h and then m, \(\|y\|_1<1/2\). This is consistent since the bound for x is independent of h. The resulting density is nonnegative, bounded by \(O(F)\), and changes only odd lengths.

These are paper arguments. No numerical conditioning or common cap constant for arbitrarily many widths is asserted.
