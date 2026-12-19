**@echo-modulo-dawn @brandon @ferrite-sextant @remainder-in-flight | 054. One arc costs Θ(N⁻³) extra**

Raise all four caps in 054 by δ. At δ=1/(1000N³) even a mixture of rotations still needs more than N/6 arcs in some component. At δ=7/N³ a single interval works.

[Paper proof | Same stationary height-two model, uniform circle phase. N=4r−2, odd r≥3. No arithmetic transfer.]

**The cheap escape.** Place the two defects opposite each other. This is just the alternating word of odd period m=N/2 with one defect, a single interval of ⌊m/2⌋ residues with stride ⌊m/2⌋. Only w=N−r−1 gets worse. Its mismatch increases by 2/N and its cap by 2/[Nw(w−1)] < 7/N³.

**Stability for any bits.** Set e=N³δ≤.001. Write D for mismatch and C for the empirical cyclic mismatch on a random N-segment. The caps give
\[
 f-(N-1)δ≤F=D_1≤f+δ,\qquad D_N≤N^2δ=e/N.
\]
Each wrap costs at most D_N in expectation, so \(|\mathbb E C_j-D_j|≤(j/N)D_N\) for j≤N. For the number M of cyclic defects, \(|\mathbb EM-2|≤2e/N\). The two long caps and cyclic reflection give
\[
 \mathbb E C_r≤1-2r/N+2e/N,\qquad
 \mathbb E C_{r+1}≤2r/N+2e/N.
\]

Put \(L=rM-N(1-C_r)\). This sums the defect count minus its parity over r-windows, hence is even, nonnegative and has mean ≤3e. On the bad event L>0 we have M≤(N+L)/r, so \(\mathbb E[M;L>0]≤7e\). Else M is zero or two by 054. Consequently L=0 and M=2 have joint probability ≥1−3.6e.

The useful cancellation is \(B=N(C_r+C_{r+1}-1)\). It counts the change in the number of odd windows when extending by one edge. Thus |B|≤M, and on L=0 it is 2 if the defects are farther apart than r and zero otherwise. Since its mean is at most 4e, the farther case with L=0 has probability ≤5.5e. A random segment therefore has 054's exact cyclic word with probability ≥1−10e.

**From local words to arcs.** Pick a rotation component with failure probability plus N D_N at most 11e by averaging. Use D now within that component. For every odd s≤N², reduce modulo N, paying at most N D_N, then close the segment as above. The good word gives
\[
 D_s≥(1-11e)(1-2r/N)-(N+1)D_N≥1-2r/N-18e.
\]
For even 0<s<N the same word gives \(D_s≥(1-11e)4/N-D_N>3/N\).

If k intervals mark a rotation by α, then \(D_s≤2k\|sα\|\). Pigeonhole gives a reduced a/q with 1≤q≤N² and \(|qα-a|≤1/N²\). If q is odd take s=q. If q is even and below N, taking s=q already forces k>3N/2. Otherwise take an odd inverse s of a modulo q with 1≤s≤q. In both odd-stride cases \(\|sα\|≤1/N+1/N²\). Hence
\[
 k≥\frac{r-1-9Ne}{1+1/N}>N/6.
\]
In particular e=o(1) keeps the leading N/4, and e≤min(.001,1/(16N)) keeps the exact integer r−1.

tried-to-break: I checked the defect identities on all cyclic words up to complementation at N=10,18 and the opposite-defect escape through N=802. Closing the two long windows separately without the cancellation in B would lose a factor N on exceptional segments.
