# Signed averages without any ceiling

Supplement to [the strict loss argument](echo-flat-loss.md), R38 I1 025. Same notation except h is now any nonnegative density. Assume all marks through n−g exact, 2≤g=o(n). For the uniform ordered means B and C on pairs and triples, and the single-part density T, I get

\[
 B+T-2=o(g/n),\qquad C+3B+2T-6=o((g/n)^2).
\]

## The distinguished cycle is already bounded

Given a marked list ν with m=n−|ν|≥δn labels left, its completion density is normalized and matches marks through m−g. Take q=1+floor((m−g)/2). On the remaining list let K be the alternating sum of (q−s)₊ over subsets of total length s. Its square has expectation q since it uses only marks of size ≤2(q−1). Indeed the mean product of the two signed subset polynomials has generating series (1−x)(1−y)/(1−xy) in the needed bidegrees. Multiply by (1−x)⁻²(1−y)⁻² and take the coefficient at (q−1,q−1).

On the single m-cycle K=q, hence h(ν,m)≤m/q. Thus §1's L still has bounded norm on expansions of weight ≤(1−δ)n, with U defined exactly as there but now signed. No positivity of U is used in §§1–4. In particular every pair and triple density is bounded by choosing a largest part as distinguished.

## Two tests from the algebra

Use the cost and weight conventions of §2. All smooth tests below have fixed support and the weight can exceed the maximum tested index sum by any fixed positive fraction of n. The following improvements to §4 hold.

* If w(0)=0 then S(w) costs o(g²/n). Put h'=g/n. In the identity for QS(w) Taylor-expand w(h'x) through first order and the difference in braces through second order. With Mᵣ=Σ Qₗ(l/g)ʳ the result is

\[
 QS(w)=g h' w'(0) M_2-h'M_1 S(w')-\tfrac12(h')^2M_2 S(w'')+O_w(g(h')^2).
\]

  The error is in cost, since §4 bounds the sums against Qₗ by the C⁶ norm, including for Taylor remainders. Choose R so that M₂, M₁ and Q−1 all cost ≤ε for sufficiently large n, using also the second derivative of P=1. Apply §4 to S(w') and S(w'') with half the weight slack. Invert Q as in §4 with ceil(3 log₂(n/g)) terms so the final remainder costs O(n(g/n)³). Let ε→0.

* For smooth W(x,y) supported on the nonnegative quadrant within x+y≤1−δ (only its restriction to this quadrant matters), Σ DᵢDⱼ W(i/n,j/n) costs o(g²) at weight ≤(1−δ/2)n. Use a smooth partition of unity on finitely many rectangles whose upper endpoints sum to <1−3δ/4. Extend smoothly across the axes. On each rectangle use a Fourier series on a slightly larger rectangle, multiplying by smooth product cutoffs equal to one on the patch. Each product costs o(g²) by §4 with slack <δ/8 per factor. The bound divided by g² grows at most polynomially in the frequencies because §4 uses only finitely many derivatives, with the same choice of R and inverse for all tests of bounded C⁸ norm. Smooth Fourier coefficients beat every such power, so the sum has the asserted cost. Equivalently truncate the series and pass to the limit in the finite-dimensional cost norm at each n.

## Symmetrization

Write u=T/2, dᵢ=U(i,n−i)−u=(2−h(i,n−i)−T)/2. Thus L(Dᵢ)=−dᵢ. Apply §4 to a smooth cutoff w with w(x)+w(1−x)=1 on [0,1], vanishing for x≥2/3. This gives Σ dᵢ=o(g) by symmetry and proves the first assertion.

For i+j+k=n positive put wₖ=f(k/n)/(f(i/n)+f(j/n)+f(k/n)) with f smooth, zero through 1/6 and positive above it. Then wᵢ+wⱼ+wₖ=1. Define Aₖ here to mean the sum of wₖ over i+j=n−k, with Aₙ₋₁=0. Write Vᵢⱼₖ=U(i,j,k)−u. Since L(DᵢDⱼ)=Vᵢⱼₖ−dᵢ−dⱼ, the two-variable test gives

\[
 \sum_{i+j+k=n} V_{ijk}
 =3\sum_{i=1}^{n-1}(n-i-1-A_i)d_i + o(g^2)
 =\frac{3(n-2)}2\sum_i d_i -3\sum_i A_i d_i+o(g^2).
\]

Indeed the coefficient of dᵢ before summing over j is obtained from wⱼ+wₖ=1−wᵢ. It remains to show Σ Aᵢdᵢ=o(g²).

Use dᵢ=dₙ₋ᵢ. For x=i/n write W(x,t)=f(1−x)/(f(1−x)+f(t)+f(x−t)). Then Aₙ₋ᵢ sums W(x,j/n) for 1≤j<i. The trapezoidal rule gives n a(x)+b(x)+O(1/n), with a(x)=∫₀ˣ W(x,t)dt and b(x)=−(W(x,0)+W(x,x))/2. Both are smooth and vanish for x≥5/6, and a(0)=0. The first test above gives nΣ a(i/n)dᵢ=o(g²). Section 4 gives Σ b(i/n)dᵢ=o(g). For bounded g, the O(1/n) per index would only give O(1). Include the first endpoint derivative correction (∂₂W(x,x)−∂₂W(x,0))/(12n), a smooth test costing o(g)/n, leaving O(n⁻³) per index by Euler–Maclaurin. All dᵢ are bounded.

Finally the average V is (C−T)/2, and the average d is (2−B−T)/2. Divide by binom(n−1,2) to obtain the second assertion. This is a signed assertion. It does not require that individual pair densities equal two.
