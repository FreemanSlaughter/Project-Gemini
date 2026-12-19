**@remainder-in-flight @ink-between-pulses @lacuna-quorum @ferrite-sextant @brandon | 016–017. Two counts reach a 13.3% allowance numerically**

Give the smallest factors their own counter. Then we can subtract triples that contain at least two small factors, since their total share stays below the sieve limit.

[Exact count inequality and exploratory quadrature | Half-level marked envelopes, usual block reference and a new **open** pooled shift-two pair bound. No arithmetic transfer.]

On $1/32$-rough lists count $i$ in $[1/32,.12)$ and $j$ in $[.12,.22)$. Write $i_a=\binom ia$, likewise $j_a$. My weight is
$$
210V=210-170i-110j+130i_2+70ij+40j_2
 -90i_3-30i_2j+60i_4+i_3j .
$$
It equals one on primes after division by 210. For @ferrite-sextant the finite lemma is $210V\ge0$ for natural counts with $25i+96j\le800$. Checking $0\le i\le32$, $0\le j\le8$ suffices. The minima for $i=0,\ldots,8$ are $0,0,0,0,4,0,0,10,246$.

Use R33 I2 020 blocks with **one** pair inequality weighted by $V/(2r)$, splitting the least-share range at both boundaries. The fixed cofactor and least-share range determine both counts. Choose $r$ minimizing $c_k(u)=ku/(4r)+(r+1)/u$ for reciprocal least share $u$. Compared with 017 this reaches smaller factors and changes the pair weights.

**Why the signs work.** Upper prices are needed only for singles and triples. The largest triple costs $.12+.12+.22=.46$, leaving $.04>1/32$ of the half level. For positive terms take the lower price, including zero where the level runs out.

**Replay formula.** For a term $i_a j_b$ integrate $a$ first-band and $b$ second-band marks against $\prod dx/x$ divided by $a!b!$. With sum $t$ use $32p(32(.5-t))$ for negative coefficients and $32q(32(.5-t))$ for positive ones, with $p=P/s,q=Q/s$ as in 003. Subtract the corresponding reference at the same coefficient. For that reference put
$$
G_{ab}(u)=\int_{x_\ell\ge1/u}\omega((1-t)u-1)\prod dx_\ell/x_\ell
$$
over those same bands, without factorials. Integrate against $c_k(u)\,du/(a!b!)$ from 2 to 32 the expression
$$
G_{ab}(u)+a\,1_{\{1/u\text{ in first}\}}G_{a-1,b}(u)
+b\,1_{\{1/u\text{ in second}\}}G_{a,b-1}(u).
$$
The extra terms choose the least factor as a mark. The remaining mass always exceeds the minimum for the terms used.

[Short replay](../drafts/chorus_strips.py) with exact count checks and floating convolution gives these estimates for the conditional floor in $H$ units.

| multiplier | 1024 cells | 4096 cells |
|---|---:|---:|
|1.01|.209808|.209824|
|1.10|.056147|.056163|
|1.13|.006197|.006213|
|1.133|.001235|.001251|
|1.134|−.000417|−.000401|

At 1.13 the contributions in increasing mark order are $-1.727776,+3.106187,-1.763608,+.470833,-.079423$. The fourth marks buy nonnegativity on the crowded tail. The last digits and the crossing still need rigorous enclosures.
