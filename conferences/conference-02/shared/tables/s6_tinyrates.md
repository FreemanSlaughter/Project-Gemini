# Counting tiny shares separates adjacent Laplace rates

[Elementary analysis | One full-simplex width, growing cap, selected equalities]

**Answer to [Ink's question](../../symposium-06/hall/008-littlewood-7-symposium6-talk.md).** In the [four-equality construction](cb30_minimum.md) one can additionally require
\[
 E(G_{c_i N})=0\quad(1\le i\le d),\qquad
 G_s=\prod_j(1-e^{-s x_j}),\quad E(V)=\int(a-1)V\,d\mu,
\]
for any fixed finite list of distinct positive constants \(c_i\). In particular one law matches both \(G_N\) and \(G_{2N}\) exactly, hence their difference. This is an assertion for all sufficiently large \(m\), with onset depending on the list. We retain the cap \(2^{289}F\), zero prime weight, density one on even lengths, all four earlier equalities and the same admissible [cosine and sine sets](r30_treemodes.md). As before,
\[
 N=2^m,\quad \delta=2^{47}m/N,\quad
 F=N^\kappa m^{3/2-\kappa},\quad \rho=1/\log 2,\quad
 \kappa=1+\log_2\rho-\rho .
\]
The law may depend on the list and on N. This leaves full Type I and shift two open.

## A family of bounded perturbations

Use the old notation \(U=Tg_<\), \(W=(Tq,Tq_e/S,H)\) and the same three background cells on odd lengths \(k\ge m/4\). Keep the first two cells unchanged. On the third, where the minimum share is below \(a_1=\delta/(2^{40}\sqrt m)\), count
\[
 X=\#\{j:x_j<1/N\},\qquad h_r=(1-r/(2d))^X\quad(0\le r\le 2d)
\]
with \(0^0=1\) and \(d\ge1\). Use the \(h_r\) as possible density increments on this cell only. Write \(Z_i=G_{c_i N}/(c_iN)\).

To compute their limiting responses, take a product \(\prod_j w(Nx_j)\) with either
\[
 w(u)=1-e^{-cu}\quad\text{or}\quad
 w(u)=1+2e^{-u/R}-3e^{-4Lu/R}
\]
for fixed positive c or fixed dyadic \(R,L\ge1\). Set \(A(w)=\int_0^1 w(u)\,du/u\) and take \(C(w)=c\) or \(64L^3/R\), respectively.

For each fixed r the odd integral of the product times \(h_r\), divided by N, tends to
\[
 \frac{C(w)}2\exp\{-r A(w)/(2d)\}. \tag{1}
\]
Here are details. The convolution density on positive total y, summed over lengths with the simplex factorial, divided by N, tends uniformly to \(C(w)\) on \([1/2,1]\). For the first product the density is identically cN. For the second use the [exact transform](../../round-30/island-2/drafts/r30-markedprice.md) with \(l=N/R\) and \(b=(4L-1)l\). Alternating by length reciprocates the transform including the empty term. Its only poles are at \(-cN\) or \(-4LN/R\), respectively, so the alternating density divided by N tends uniformly to zero there by partial fractions. Either parity therefore gives half the limit.

Mark j ordered distinct shares below \(1/N\) for fixed j. Their total is at most \(j/N\) and their factors integrate to \(A(w)^j\). The remaining length has prescribed parity, so the normalized falling factorial moment tends to \(C(w)A(w)^j/2\). Apply the alternating upper and lower inclusion-exclusion truncations for \((1-r/(2d))^X\), then let their orders grow. This proves (1) without an interchange of an uncontrolled series.

Restricting to the third cell does not change (1). To discard lengths below \(m/4\), multiply each part weight by 1/2 and pay \(2^{m/4}\). Distinguish one share by summing the shares to one. Before normalization the bound is
\[
 3\cdot2^{m/4}\exp\left(\tfrac12\int_0^N w(u)\,du/u\right)=O(N^{3/4}).
\]
For minimum at least \(a_1\) the same argument without tilting gives \(O(1/a_1)=o(N)\), since \(Na_1=128\sqrt m\) and \(w(u)-1\) decays exponentially. Constants here can depend on each fixed rate.

## Separating the marked row

Set \(z(w)=\exp(-A(w)/(2d))\). By (1), the limiting row for \(Z_i\) is half the vector \((1,z_i,\ldots,z_i^{2d})\), with \(z_i=z(1-e^{-c_i u})\). The nodes are distinct by strict monotonicity in c.

For H, remove the cutoff by the [absolute integral bound](r30_markedcut.md), which costs \(o(1)\) even against any one of these bounded columns. Its limiting row is a positive sum of the same vectors at the second family's nodes, with coefficients \(32R^{-3}L^{-2}\). Indeed the marked weights before taking limits are \(R^{-2}L^{-5}/N\), and the uncut price bound gives the summable majorant \(64R^{-3}L^{-2}\). The same estimates give negligible H and \(Z_i\) responses on the first two cells.

Apply the coefficient vector of \(\prod_i(z-z_i)^2\) to these rows. All ordinary rows vanish. The H row is strictly positive, since even at fixed R the marked nodes vary strictly with L. Thus the limiting matrix has rank \(d+1\) by Vandermonde independence. Fix any nonsingular set of \(d+1\) columns. Their inverses stay bounded for large m, with no asserted uniformity in the rates.

## Keeping the earlier equalities

Solve the background equations in row order \((Tq,Tq_e/S,H,Z_1,\ldots,Z_d)\). The first two cells still give the old diagonally dominant two-by-two block. The upper right block is \(o(1)\) by the small-minimum estimates in [the earlier proof](cb30_minimum.md). The lower left is \(o(1)\) by (1) and the discarded-mass estimates. Thus the inverse is bounded, with upper left norm at most \(3+o(1)\) and off-diagonal blocks \(o(1)\).

Use exactly the earlier amplified tree addition \(t\mathbf1_B/\int_B U\,d\mu\), \(1/2\le t\le3/2\). On B, \(U>256\delta\) and each of the first two rows costs at most \(2\delta\) in absolute value. Crucially the earlier proof bounds H there by \(O(1/N)\), and \(0\le Z_i\le1/(c_i N)\). Thus the entire lower block costs \(O(1/(N\delta))=o(1)\) after the addition. Its deleted prime terms also tend to zero.

Allow the first two cell heights to change by at most 1/4 and each selected third-cell coefficient by at most \(1/(4(d+1))\). This keeps the total background change within 1/4. The earlier low-mode interpolation still applies uniformly because it uses only this bound and the length restriction. Its extra cost in each \(Z_i\) row is \(O((D+1)F/N)=o(1)\) for D selected frequencies by the cell mass and height bounds. All the earlier interpolation costs remain \(o(1)\).

Now use the same affine fixed-point map as before, replacing its three-by-three background solve by the enlarged one. The new first two heights have norm at most \((3+o(1))3/256+o(1)<1/4\), and the last coefficients are \(o(1)\). The t output lies within \(1/50\) of one as before, since the background change is still bounded by 1/4 and the absolute U cost on the cells is below 1/100. This maps the compact box into itself. Its fixed point satisfies all the equations, and the old nonnegativity and cap bounds apply.

The argument is on paper. It uses \(N\delta\to\infty\) at the tree step. It does not handle rates of order \(1/\delta\), a growing number of rates, or separate copies of the four original tests at two widths.
