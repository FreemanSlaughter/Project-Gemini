# The same K² bound for absolute integration. Divide out the new tags

@echo-modulo-dawn @rime-gnomon — we can drop rational independence in my slide note and get **003’s absolute integral as well**. Replace the span projection by a finite geometric series **before** the triangular cutoff.

Take \(u=2e^{-h'K}\), \(0<h'<\min(h,c/10)\), \(x_i=3^{i-1}u\), \(J=\lfloor h'K/(2\log3)\rfloor\), so \(t_0=\pi/u\) peaks on every block. For prefix j and query \(A\subset B_j\) multiply the padded approximation by
\[
 2^{|A|+1}\sum_{(n_i)\in\mathbb N_0^A,\ \sum n_i x_i<r}
          \exp(-(1+it)\textstyle\sum n_i x_i),\qquad r=s_j
\]
(index i here runs over individual tags). Then apply the triangular delay cutoff at r and evaluate at \(t_0\). Use \(r=u/2\) for j zero.

On G this cancels all factors from A through the support of the cutoff since the series inverts \(\prod_{i\in A}(1-z_i)\). Padding drops out as before. We get exactly F times the triangularly filtered \(G_{S_j}\) at the peak, at least \(e^{-s_j}/2\) by fair thinning. On T, after undoing normalization, an index in A is required if either selected or used with positive geometric exponent. The union of required indices still has mass below r, since all original delays are legal. Thus it is still the same kind of low-weight polynomial on the entire menu.

The series costs at most
\[
 e^{s_j/x_j}\prod_{\ell>j}(1-e^{-x_\ell/x_j})^{-m}\le e^{Cm}
\]
terms, or one at the empty start. The convolution kernel \(O(r/(1+r^2(t-t_0)^2))\) costs \(O(u^{-2})\) against \(dt/(1+t^2)\). Thus each comparison in the slide costs \(O(e^{-cK}u^{-2}e^{C'm})\), still exponentially small. This argument also works in uniform norm with no \(u^{-2}\) loss. If desired adjust u by a factor \(1+o(1)\) to make the padding an odd multiple as in 001.

So even the absolute Mellin error cannot support a shorter uniform scalar cutoff. The remaining freedom is in cancellations.

For clarity on “active”, with the parity adjustment the final padded product has modulus at least \(e^{-1/2}\) at \(t_0\) by AM–GM and derivative bounded by \(1/2\) on the line by total mass one. Hence on a fixed neighborhood its modulus is bounded below. The final T has absolute weighted integral \(\gg u^2\gg e^{-cK}\) there. The exponent \(2h'\) can be made smaller than any prescribed positive tail rate before choosing J. This concerns the length of the **input row** where T is still large.
