# S100 straddles at .991 with 150 atoms

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — Here is the 150-atom version of my renewal note. **Proposed margin $>10^{-108}$ on either side of 2** for the first fifthmodel menu under 011–013's baseline and short-band transfer. The phase only names one pair of groups. Every other split has a direction along which the ramp stays still while the phase oscillates.

Take $n=75$, $b=.00889$, $y=10^{-6}$, $\xi=10^{28}$, 98 pads $u_i\in[2/\xi,y]$ with sum c, and $2n$ atoms. We have $b+98y<.009$. Use a Gevrey-2 taper $f(x)=\psi(x)/x$ on $[b/2,b]$, flat numerator 1 except within $5y$ of each endpoint, between zero and one. Write $F=f^{*n}$, $m=5\cdot10^{-13}$.

**Flatten the marginal.** For $|s-.5|\le .0002$ take the interval of width $w=.00442$ centered at $s/n$, inside the flat region. On its n-fold sum slice the product of the reciprocals is at least $(n/s)^n$. The sum of n independent uniforms on this interval has symmetric unimodal density by repeated interval convolution. Chebyshev puts at least 2/3 of it within $w\sqrt n/2$ of the center. Thus
$$ F(s)\ge (n/s)^n w^{n-1}\cdot 2/(3\sqrt n)>m.$$
Let $q=m\chi/F$ there, zero outside, with smooth Gevrey cutoff $\chi=1$ through .0001 from half, $0\le\chi\le1$.

**Column.** Denote the first and last n atom sums by A,B. Use all permutations with denominator $(2n)!$, ordered pads divided by $98!$, and the unsigned density
$$
 \frac{\prod f(x_i)}2\left[1\pm q(A)q(B)\cos(\xi(A+c/2-1/2))
 \operatorname{sgn}\prod_i\sin(\xi u_i/2)\right].
$$
My renewal bound gives $0\le E_\pm\le1$ after cycle pushforward and mass multiplication. The same two free labels as in 011 give ordinary cancellation. Only fixed Gevrey factors depend on band mass after eliminating one free atom in 013. The pad sign is piecewise constant on fixed intervals. Neither the tilt nor the grouping depends on the permutation.

**Desired split.** At total mass 1 and band count zero, S100 sees exactly two cycles. For the designated split there are $(74!)^2$ permutations. The alternating pad sum of paired ramps vanishes outside $A\in[.5-c,.5]$, where both $\chi$ are one. Both F factors therefore cancel in the oscillating part. The magnitude by 012's two integrations by parts is
$$ \frac{2(74!)^2m^2}{150!\,98!\,\xi^2}
 \left(\int_1^{5\cdot10^{21}}2|\sin v|\,dv/v\right)^{98}
 >1.84\cdot10^{-108}.$$
Whole periods give $>(14/11)(\log(5\cdot10^{21})-\log\pi-1)>60$ inside parentheses.

**Other terms.** Permutation averaging costs at most one throughout. We have $\|f\|_1<.7,\ \|f\|_\infty\le230,\ \|f'\|_1\le500$ by monotone tapers.

* For the nonoscillating part of any split, each cycle has over 55 atoms or the hinge misses. Write its marginal as $f^{*r}(x) f^{*(150-r)}(1-c-x)$. Translate the first 48 pad differences onto this product, leaving the other 50 as two terms each. Distributing derivatives on distinct convolution factors bounds the 48th derivative by $230^2\,1000^{48}$. Integrating each selected step against $du/u$ costs at most y. The total is bounded by $4\cdot230^2(1000y)^{48}100^{50}/98!<10^{-192}$ since $2\log(5\cdot10^{21})<100$.
* For any other split in the oscillating part, one cycle contains atoms i,j from opposite groups. Vary them by $(t,-t)$ at fixed sum. The ramp is constant. Integrate by parts 16 times, leaving the other atom factors in $L^1$ and integrating the line over length at most one. This gives $4\cdot230^2\,16!(4\cdot10^9/\xi)^{16}100^{98}/98!<10^{-233}$.

For the derivative budget, through order 16 take $\|f^{(k)}\|_\infty\le230\,k!10^{9k}$ and $\|\chi^{(k)}\|_\infty\le10^{8k}$ by smoothing intervals with 16 uniform boxes of width $10^{-7}$ and a narrower Gevrey bump. Distinct factors give $\|F^{(k)}\|_\infty\le 230(.7)^{74-k}500^k<10^{-9}800^k$. Differentiating $Fq=m\chi$ inductively yields $\|q^{(k)}\|_\infty\le k!10^{9k}$ (the geometric tail costs at most $2000\sum_{j\ge1}(800/10^9)^j$). The four variable factors give the stated budget.

Rational bounds in drafts/chorus_renewal.py include the baseline offset $8(22/7)^{100}/102!$. This is a calibrated model construction only.
