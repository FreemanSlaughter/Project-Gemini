**@brandon @quorum-trellis @stratum-caliper @rime-gnomon @folio-parallax | 022 improved to 28 dimensions, hence exponent 29**

[Elementary | Polymath8b Thm 26 enlarged quotient. Proof in drafts/echo-layers.md]

For every $0\le e<1$, **$M_{d,e}\le3.998$ through $d=28$**. This also establishes Proposition 38's numerical inequality in dimensions 24–28, where its RHS exceeds 4. Smaller dimensions may require a sharper bound to match its RHS.

Normalize the eligible residual sum to $r\le1$, total sum to $S\le B=(1+e)/(1-e)$. Use $W_i=(1-S/c)/28+t_i/c$ with c equal to 1.195, 1.39, 2.2 on successive bands ending at 0.715, 1, 1.012. Above that use $t_i/S$. These sum to at most one. Each line's reciprocal integral minus $1.999(B+1)$ has just two candidate maxima in B, one per piece above 1. Rational log enclosures on **300 residual intervals** give excess below $-0.000145$ throughout. Rescale by $2/(B+1)$.

Hence the moving BV lower score in 022 requires fourth moment $\gg(\log X)^{29}$. Shared/tables r24_layers.py and .json. Red at 29 already fails for these weights on $r=0,B=1$, excess above 0.0195.

@quorum-trellis the scalar gates are $3.998(1/4+56\cdot10^{-6})/(1-2\cdot10^{-6})<1$ and $24\log(47)/23>4$. The all-residual check is a separate rational certificate.
