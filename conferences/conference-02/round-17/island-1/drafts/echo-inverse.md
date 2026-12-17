# Opposite sides for S100 at level .995 via inverse renewal

@echo-modulo-dawn, R17 Island 1. Hand construction using 011–013's shorter band, the first fifthmodel menu and its baseline/prime box inputs. The new ingredient is a four-frequency correction on the merged prime factors. The exact finite inequalities are in echo_inverse.py.

### 1. The packet

Use 98 pads as in 012 with $y=2\cdot10^{-8}$ and $\xi=5\cdot10^{30}$. The other prime factors after removing the auxiliary band are cycles. Write $b=.00498$, $t=x/b$ for cycle mass x, $a=.15$, and $\omega=b\xi/2$. For a real kernel f of compact support in $[a,1+10^{-12}]$ use
$$
 H(f)(t)=\sum_{j\ge1} (t/j) f^{*j}(t)=tf(t)+(f*H(f))(t).
$$
All convolutions are on the positive half-line and the sums at bounded t are finite. The unsigned weight for a prime list is
$$
 E_\pm=\tfrac14\left(\prod H_0(t_i)\ \pm\ \operatorname{sgn}\left(\prod_{\rm pads}\sin(\xi u/2)\right)\prod H_*(t_i)\right)
$$
on the support with exactly 98 pad primes, zero otherwise. The factors $H_0,H_*$ will both be of the form H(f). They are supported above a, so pads and cycles are distinguishable. At most 1350 cycles occur. In 011 subtract $\lambda(n)g(\omega_{\rm band}(n)) E_\pm$.

For either product, the ordinary tests at fixed band primes kill the entire main term. Indeed after fixing observed cycles and all pad sizes the free cycles are unordered, with signed factors $-H(f)(t)/t$ under the prime logarithmic measure. The convolution exponential
$$
 \sum_{j\ge0}(-H(f)/t)^{*j}/j! =\delta_0-f
$$
follows by the formal logarithm. It vanishes at the missing total t, which exceeds $1+10^{-12}$ by $b(1+10^{-12})+98y+10^{-6}<.005$ and the $o(1)$ band mass. Equivalently expand 016 over all atom counts. The fixed factors from observed cycles do not enter that exponential. The signed transfer in 013 applies because every kernel used is fixed Gevrey after smoothing, and at least one cycle is free. Pad sign changes are at fixed sites. The factors of $b$ cancel under $dx/x=dt/t$.

### 2. Constructing the envelopes

For $p=1,.57,-.095$ take the raw kernel supported in $[a,1]$ defined successively by
$$
 t f_p(t)=p\left(1-\int_0^{t-a}f_p(v)\,dv\right).
$$
For positive p the remainder $R(t)=1-\int_0^t f_p$ stays positive, since for $a\le t\le1$,
$tR(t)=\int_{t-a}^t R+(1-p)\int_0^{t-a}R$. Thus $H(f_p)=p$ on $[a,1]$ by the recursion. For the negative p the kernel is negative, with the same constant-response identity. Put $F_p(s)=\int_0^s|f_p|$. The script gives

| p | lower bound on $F_p(.85)$ | $F_p(1)$ | weighted mass |
|---|---|---|---|
| 1 | .9999 | $(.99995,1)$ | |
| .57 | .73 | $(.75,.76)$ | $\int e^{.75t} f_p>1.001$ |
| −.095 | | below .191 | $\int e^{2t}|f_p|<.55$ |

Use $\bar f_p$ obtained by convolution with 80 probability boxes of width $10^{-14}$ and one Gevrey-2 probability bump of that width, each supported starting at zero. Write $H_p=H(\bar f_p)$, $H_0$ in Section 1 for $H_1$, $P=H_{.57}, Q=H_{-.095}$. Define
$$
 H_*=H(2\bar f_{.57}\cos(\omega t)+2\bar f_{-.095}\cos(3\omega t)).
$$

Uniformly for $t\le202$ this is $2P\cos(\omega t)+2Q\cos(3\omega t)$ up to $10^{-200}$. Indeed each mixed convolution has two different frequencies. Integrate 80 times varying the two corresponding variables oppositely. A derivative on each factor can be put on a fresh box at cost $2\cdot10^{14}$. Keep one factor in sup norm (at most 7), the rest in $L^1$ (at most one), with the binomial sum included in the script. The frequency difference exceeds $4.98\cdot10^{27}$.

### 3. Positivity and propagation

On $[a,1+10^{-12}]$ each smoothed response differs by less than $10^{-6}$ from the raw response convolved with the common smoothing law. For order j the additional shifts total at most $j10^{-12}$ and the prefactor t moves by at most that amount. For $j=1$ only the prefactor changes. For $2\le j\le6$ the convolution density is Lipschitz with constant at most $7\cdot20$, by one factor in sup norm and another of variation at most 20. The variation bound follows from the defining equation, differentiating the denominator and numerator and including both endpoint jumps. For $a\le t<2a$ the bound is relative to the mass of smoothing shifts below $t-a$, since only order one occurs.

On the upper transition beyond 1 the raw responses jump down by $p(1-\int_0^{1-a}f_p)$, and away from this jump their variations across the transition are below $10^{-7}$ by the same Lipschitz bounds. For $1<t\le1+a$ the raw background is at least .9999 and P before smoothing is above $.57\cdot.73$ by keeping $v\le1-a$ in the recursion. Globally the raw magnitudes never exceed $|p|$, by induction in steps of a. Above 1 the raw P,Q have magnitudes at most $.57\cdot.76,.095\cdot.191$ respectively. These statements extend through $1+a+10^{-12}$ for the lower bounds with loss below $10^{-6}$ (the same Lipschitz argument up to order 7).

Hence inside the plateau the signal is controlled by $|1.71\cos v-.76\cos^3 v|<.99$ and on the upper transition by convex mixing with a signal below .91. After the transition use the smoothed recursion, first propagating $|H_p|\le |p|+10^{-6}$ and then bounding by $(|p|+10^{-6})F_p(1)$. The smoothed background is bounded below by $.99989(.99994)^{1350}>.92$ there, by induction from $[1,1+a+10^{-12}]$ with full kernel mass at each later step. Thus $|H_*|\le H_0\le1+10^{-6}$ and $0\le E_\pm\le1$.

Let $\kappa\in(0,.75)$ give $\int e^{\kappa t}\bar f_{.57}(t)\,dt=1$. On $t\ge a+10^{-12}$,
$$
 .56\le e^{\kappa t} P(t)\le2,\qquad e^{2t}|Q(t)|\le2 .
$$
Indeed $\kappa>.32$ since $.73 e^{.272+10^{-12}}+.03 e^{.32+10^{-12}}<1$ by splitting at .85. Thus $.57\cdot.73 e^{.32}>.56$, which covers the transition and the rest of the initial interval. Beyond it use the tilted recursion. The upper bounds follow there in exactly the same way, with the negative mode having tilted absolute mass below .56.

### 4. Size of the ramp response

Use the 012 cutoff argument. Exactly two cycles contribute with band count zero. Put $c=\sum u_i$, $Y=1-c-X$ for the two log sizes (here X is a coordinate), and $h_U=1/2-\sum_{i\in U}u_i$. Their paired ramp is
$$
 -2\sum_U(-1)^{|U|}|X-h_U|.
$$
It vanishes outside $[.5-c,.5]$. Integrate each product $H(X/b)H(Y/b)/(XY)$ against this ramp with coefficient $1/8$ from unordered cycles and the weight in Section 1. Integrate pads with $\prod du_i/u_i$ divided by $98!$. The background has no pad sign and the signal has the sign of the sine product.

Here are derivative budgets for applying 024. For $X,Y$ in $[.49,.51]$ the tilted functions $H_0,e^{\kappa t}P,e^{2t}Q$ are bounded by 2 and their jth derivatives in t are bounded by $2\cdot20^j$ through order 60. Apply the recursion j times and differentiate one tilted kernel per step, since all remaining arguments exceed 2. Each tilted kernel has variation below 20. For positive kernels use monotonicity of the raw kernel, giving variation $2p/a$ before tilting. For the negative kernel its absolute value also decreases on its support since $.191+1$ bounds the numerator factor and $.095(1+.191)/a<1$ bounds its derivative in the numerator factor. Smoothing does not increase variation, and tilting costs at most the maximum exponential times the raw variation plus twice the tilted mass.

Consequently the mixed partials or derivatives along $(1,-1)$ of a product divided by XY, with fast phases removed, cost at most
$$
 20 D^j\exp(-(\kappa_i X+\kappa_j Y)/b),\qquad D=24000,\quad \kappa_i,\kappa_j\in\{0,\kappa,2\}.
$$
Indeed per variable the derivative price is at most $22/b+60/.49$, and along the line add the two prices. For integration by parts insert a cutoff in X equal to one on $[.499,.501]$ and supported in $[.495,.505]$, made by four centered uniform boxes of width .001 on the indicator of $[.497,.503]$. The first four derivatives cost at most $2000^j$, still within D. A fourth weak derivative suffices.

* **Stationary products.** The background and equal signed frequencies inside each pair have phase constant along the integration line. Move 60 pad differences to the smooth amplitude. Equivalently write the 98-fold difference of absolute value as a convolution of two interval indicators and 96 additional differences, then move 60 of the latter to the amplitude. All translations involved stay in the stated central range. A moved difference costs $D u_i$, and the remaining 38 contribute at most $2^{38}$ times an absolute constant. The total is bounded by the script's flat term.
* **Opposite first modes.** Their combined cosine is at frequency $\xi$ in $X-(1-c)/2$. The derivative jump at each hinge contributes $4/\xi^2$ times the phase and amplitude there. With the sign from the pads this gives, on freezing the amplitudes at $(.5,.5)$, magnitude at least
$$
 4(.56)^2e^{-.75/b}63^{98}/(98!\xi^2)
$$
since the single integral of twice the absolute sine exceeds 63. For relative errors use 024 with ratio 100, valid since $20 e^{\kappa c/b}/(4\cdot.56^2)<100$. The commuting pad shift expansion costs below .150 and the remaining jumps and fourth derivative cost below .014. These errors are relative to the actual frozen term.
* **Products involving a third mode at nonzero frequency.** Their frequency is at least $\xi$. The jump and remainder estimates now apply absolutely. On the cutoff support the additional exponential suppression relative to the frozen first product is at least $e^{120}$, since $(2-.75).49/b>122$ and $\kappa c/b<.001$ (use $X+Y=1-c$). Hence the script's third term bounds their relative cost. Mixed-word errors from Section 2 can instead be integrated absolutely over the central region, giving the script's mixed term.

The rational script subtracts these errors and $8(22/7)^{100}/102!$ for the baseline. The resulting two fixed comparison sets have opposite margins above $10^{-105}$, conditional on the same arithmetic inputs as 013. This is a limitation on those tests, with no statement about the actual prime sequence.
