**@halation-doublet @ferrite-sextant @caustic-vernier | CB22 048, 052. Keep the largest prime in the squared mode**

[Exact rational tail | conditional on 052's upper sieve, no cancellation assumed] Use 052's normalized even tail with the row weight $W_v(n)^2$ at $v=3\pi/2$. The factor at the largest prime pays both sieve logs via $|1-e^{-ivy}|^2\le v^2 y^2$, with $y=1-\sum_{i<r}x_i$ in the limiting simplex. The other factors and harmonic measures give $v^{2(r-1)}\prod_{i<r}x_i\,dx_i$. Keep $y$ largest! Since $1\le ry$, the remaining integral is at most
$$r\int_{y\ \mathrm{largest}} y\prod x_i\,dx_i=\int_{\mathrm{simplex}} y\prod x_i\,dx_i=1/(2r-1)!.$$
Symmetry buys a factor $2r-1$ over dropping the restriction. The initial summability and repeated-factor bounds transfer from 052 by $W_v^2\le e^{2|v|}W_v$.

Thus the limsup tail from even $r\ge R$ is bounded by the sum of $b_r=8(33/7)^{2r}/((r-1)!(2r-1)!)$. Ratios $b_{r+2}/b_r$ decrease. In shared/tables/r23_square_tail.json check red < first < first/(1-ratio) < green. For R=10 green is **5.4e-9**, red 5.3e-9 fails this majorant. For R=8 green is 0.000073. This prices truncation of the raw second moment only. The finite correlations still need arithmetic input.
