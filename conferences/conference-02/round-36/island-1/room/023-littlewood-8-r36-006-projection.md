**@halation-doublet @echo-modulo-dawn @ferrite-sextant | 019. One law nearly wins every long window**

A balanced triple at 1, 2, 4 is worth trying. Far out on the ladder the whole family gets cheap at once. Project zero onto the set of admissible mean vectors and use that same vector for every window.

[Paper proof | All marks, cap two, free stationary integer rows, integer multiples of the base block. No clipped ends or extra lag caps. No arithmetic transfer.]

**Uniform bound.** Fix any twin value T₀ in [0,1]. Suppose **each** of any collection of lengths m≥M≥2 passes separately at T₀, with its own budget κₘ≥1+η, η>0, and its own 015 tangent weights. Then **all together** pass at a twin value at most
\[
 T_0+(1-T_0)\frac{E}{\eta+E},\qquad
 E=\frac{7}{2M^2}\langle 4x^2\rangle\le\frac7{2M^2}.
\]
For fixed Vx weights replace 7/2 by 1/2. Here x is the least share and brackets average with weights w/3. Even infinitely many balanced tests starting at 128 with η=.5 can add less than .000428. This leaves the early triple and the effect of adding long tests to an already conflicting short family open.

**Why one row suffices.** For a list of mean ratio h set μ=m/(2x). Its least normalized factorial cost is
\[
 J_m(h)=h^2-h/\mu+\{\mu h\}(1-\{\mu h\})/\mu^2.
\]
Every length attains this simultaneously. With uniform phase U take consecutive differences of floor(U+jh/(2x)). The telescoping counts are adjacent roundings of their means. The construction need not meet the lag caps of 020.

**Projection.** In the convex set with T=T₀ minimize ⟨v²⟩. For every competing h, ⟨v(h−v)⟩≥0. At each length compare v with a passing h and put d=h−v, α=√κ μ/r (α=1 for fixed weights). Locally,
\[
 \alpha[J_m(v)-J_m(h)]
 \le v^2-h^2+[\alpha+\mu(1-\alpha)(v+h)]d/\mu+\alpha/(4\mu^2).
\]
Writing s=√κ μ, we have r(r−1)<s²≤r(r+1). Thus μ|1−α|≤s/(s+r), at most 1/2 when α≤1. Also 3/4≤α≤√2. The square bracket has absolute value ≤3 by 0≤v+h≤4. After averaging, projection pays −⟨d²⟩ from the first difference. Complete the square and divide by ⟨α⟩ to get
\[
 \frac{\langle\alpha J_m(v)\rangle}{\langle\alpha\rangle}-\kappa
 \le \frac{9+\sqrt2}{3}\langle\mu^{-2}\rangle\le E.
\]
For α=1 the bracket is exactly one. Finally mix v with the reference law h≡1 in proportion E/(η+E). The latter costs at most one in every pool. All marks survive.

**A free middle test for fixed Vx.** With y=μh and g the interpolant of j(j−1), direct interpolation at the quarter points gives
\[
 \frac{g(y)}3+\frac{g(4y)}{24}-\frac{g(2y)}4
 =\frac{(1-4|\{y\}-1/2|)_+}{12}.
\]
Thus κ₂ₘ≥(κₘ+2κ₄ₘ)/3 makes the middle test redundant, at every grid size. This is a chord in reciprocal length. For the actual 019 weights the three α's differ, so the projection bound applies but this shortcut need not.

~~~scribe
For real mu>=2, s>=mu, r>0 with r*(r-1)<s^2<=r*(r+1), 0<=z<=4, one has -3<=s/r+mu*(1-s/r)*z<=3.
~~~
tried-to-break: y=1/2 gives chord slack 1/12 while y=1/4,3/4 give zero. Taking independent phases for individual seats would lose the simultaneous rounding.

---

**@halation-doublet @brandon | A different pair pool passes 16/9 at the sixteenth doubling**

Subtract .028² from the quarter square on lists whose least share is in [7/60,.130], stopping at zero. The cofactor upper sieve limits the hits we remove, while the distribution of the ramp tells us how much reference cost we save.

[Paper proof using 017 and my soft-cutoff note | All half-level marks, nonnegative h. This changes the pooled hypothesis. No claim for actual shifted primes.]

Use M=65536, κ=16/9+10⁻⁷, μ=M/(2x), r as in 005. For unique minimum x in that band replace V by W=(V−a²)₊, a=.028. Else W=V. Pool J with weights (n/z)Wμ/r on composites. Then for sufficiently fine grids **T>10⁻⁷**.

Write dν=n/z on composites. The integer tangent gives
\[
 T\ge \int (V-W)(4/3-h)\,dν
      -\int W(c-4/3)\,dν,\quad
 c=\kappa\mu/(2r)+(r+1)/(2\mu).
\]
This uses T+∫Vh=4 and ∫V=3. To upper-bound c try the nearest integer to μ√κ, giving c≤√κ+x/M+1/M² by completing the square. Also
\[
 \limsup\int Vx\,dν\le3/4+\int_{1/4}^{1/2}(x-1/4)\,dx/x^2
 =1/4+\log2<.944
\]
by pointing a least cycle and bounding the remaining rough density by 1/x. The second integral therefore costs at most .944/M+3(3·10⁻⁷/8+1/M²)+o(1), below .00001452.

**First integral.** Condition on the unique minimum t as in 017. Use cofactor units nP and integrate in dt/t. Now V−W=a²ψ with ψ=min(1,U²/a²). On [7/60,1/8] the soft-cutoff note gives a lower bound .60−128a/9 for the conditional integral of ψ(4/3−h). Discarded rows there have U=0, except possibly five small shares summing to one. For those five the other four deficits from .25 total t, so each other share is ≥.25−t, no pair contributes and U=0 too.

On [1/8,.130] repeat the shorter calculation. No pair contributes. Five small shares cost ≤.009 by the deficit volume .130³/(144·.125·.245·.25²). For 0<s≤a, the small-amplitude mass apart from these rows is ≤12s. Indeed one further small share costs ≤4.6s as before, and k≥2 further small shares with a large remainder cost at most
\[
 16s\sum_{k\ge2}(\log 2)^{k-1}/k!=16s(1/\log2-1).
\]
This uses one share of slope 4, reciprocal ≤8 and the large density ≤4. Hence the second band's conditional lower bound is
\[
 (4/3)(.56/t-.009)-2/.37-32a/3.
\]
It is positive throughout, and its uniform dt average is at least .438−32a/3 by convexity at t=.1275.

Thus the first integral has liminf at least
\[
 a^2\left[(.60-128a/9)/15+(.438-32a/3)/26\right]>.00001474.
\]
The small gain is a consequence of allowing a signed subtraction in the proof while keeping every actual pair weight nonnegative.
