# Signed Laplace transfer for discrete harmonics

[Elementary analysis and rational arithmetic | Full simplex with the indicated odd mode equations, no Type II input]

Take the normalization in [the discrete proof](r28_discrete.md). Keep U=3000. For integer coefficients c on positive odd frequencies f below 12000, summing to zero, put $m_j=\sum c_f f^j$, $A_6=\sum |c_f| f^6$, $D=16U^2$, $F=\max f$. At $i=2u>2U$, write $z=1/(4i^2)$. The discrete coefficient satisfies
$$b_i=4i\sum_f\frac{c_f}{4i^2-f^2}
=\frac{1}{32u^3}\left(m_2+zm_4+z^2\sum_f\frac{c_f f^6}{1-zf^2}\right).$$
Thus $32u^3 |b_i|$ is at most
$$R=\max(|m_2|,|m_2+m_4/D|)+A_6/(D(D-F^2)).$$
The signed affine part is bounded by its endpoint values. In particular this estimate also handles exact cancellation of $m_2$.

The [signed Laplace majorant](r29_screen.md) for the common positive convolution sum uses $1.001/(4u^3)$ for the coefficient envelope. It applies unchanged after multiplying its bound by $R/(8\cdot 1.001)$. For $(19,-21,4,-2)$ the three moments are $-168,-3984,313126$. The charge above 3000 is at most .20977661.

Keep [the 180/244 calculation](r28_tight.md) up to frequency 3000. Thus the absolute tail above length five costs at most
$$B=3.50748986+2.18901225+1.45853747+.20977661=7.36481619.$$
The positive charge is at most $C=6.87074156+2.078156+(B+.674578)/2=12.968594655$.
The ratio $27.768018/C=1851201200/864572977>2.14117402$ gives a sufficient threshold. At cap two the projected inequality forces prime mass above .07615243. The projection hypotheses on the arithmetic sequence remain open.

Run the linked component replays, then python3 -I r30_far.py. The --red control asks for 2.142. SignedScreen.lean treats the scalar transfer and implication, with analytic and numerical enclosures supplied externally.
