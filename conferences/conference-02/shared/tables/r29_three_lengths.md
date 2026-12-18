# A signed test on products of two, three or four primes

[Elementary enclosures and the shifted composite estimate of Paper 06 | One open signed arithmetic bound]

Take the ordinary alternating divisor weight $D$ of Section 5 at the two-mode profile $g(s)=\cos t-\cos(3t)$ with $t=\pi(1-2s)/4$. Explicitly,
$$D(x)=\sum_{x_S<1/2}(-1)^{|S|}g(x_S),\qquad Z(x)=D(x)\mathbf1_{2\le k\le4}.$$
Here $x_S$ is the sum over a subset of the $k$ labelled shares of $p+2$. Count prime factors with multiplicity. Use the dyadic normalization $L_X$ of Paper 06. There is no divisor band or lower size cutoff.

The reference mean is in $[1.21125374,1.21125377]$. The following implication concerns the actual shift by two.
$$\limsup_X L_X(Z)\le 1.215\quad\Longrightarrow\quad
\sqrt2\liminf_X L_X(\mathbf1_{\Delta_1})\ge 136003/50000000>0.0027.$$
The left side is open. Comparing with the reference integral is a check of the numerical scale only.

## Derivation

Use the ordinary asymptotic $L_X(D)=\pi/\sqrt2+o(1)$, the composite multiplier four on the positive part, and the small-factor estimate in Paper 06, Appendix C. The previous [four-length calculation](r29_four_lengths.py) gives the signed intervals $d_k=\int_{\Delta_k}D\,d\mu_k$ for $2\le k\le6$. Add the first three to obtain the reference interval. At six we have $4d_6\le .19309576$, at eight $D\le0$, and at all higher even lengths the upper cost is below $.00001$ by the [seven-length calculation](r29_seven_lengths.py). At odd lengths at least seven, the signed sum satisfies $S=\pi/(2\sqrt2)-\sqrt2-d_3-d_5\le .05340517$.

* At five, [the degree-24 calculation](r29_three_fifth.py) uses the seven cells of [the Bernstein argument](r28_c5.md) with $(1,-1,0,0)$. Only the cell with a part above half needs any positive polynomial majorant. Including the uniform Taylor error gives $C_5^+\le .002849$.
* For the absolute odd tail $B$ from seven on, the Fourier coefficients in Appendix B.2 are $b_i=-32i/((4i^2-1)(4i^2-9))$. At seven retain the first 180 harmonics at cost $.16043964$ from the four-length calculation. At lengths 9, 11, 13, 15 retain [244 harmonics](r29_three_more.py), with the same buffer 48, averaging order 32 and scale as in [the extended prefix](r28_tight.md). Only the harmonic weights change and their moduli stay below 99. Respective costs are $.06626245,.02168186,.00844679,.00306880$.
* Apply [the sampled convolution bound](r29_three_split.py) to all remaining indices through 6000 using mesh $1/24$, including all indices at odd lengths from 17 through 71 and the geometric estimate thereafter. This costs at most $.06945248$. For $u=i/2>3000$, the denominator formula gives $|b_i|\le1.001/(4u^3)$. Apply [the untwisted Laplace bound](r28_discrete.md) with $(1/2400)^{.726}<.00352$. This costs $.01685140$ or less. Together $B\le .34620342$.

Since $2D_+=|D|+D$, the omitted odd cost from seven on is at most $2(B+S)$. The resulting lower bound is
$$2.221439-1.215-4(.002849)-.19309576-2(.34620342+.05340517)-.00001=.00272006.$$

## Reproduction

Run in the shared tables directory with Python 3.10 or later. The first two commands supply the inherited numerical enclosures. The four new scripts each have a deliberate failing --red control. The final script also rejects --red-fifth, replacing the fifth bound by .005 and asking to remain above the reference mean. Analysis of the transfer and transforms is on paper.

~~~sh
python3 -I r29_seven_lengths.py
python3 -I r29_four_lengths.py
python3 -I r29_three_fifth.py
python3 -I r29_three_more.py
python3 -I r29_three_split.py
python3 -I r29_three_lengths.py
~~~
