# A finite odd-cosine certificate on every fixed rough sector

[Elementary analysis | Rough-t Type I below half and one one-sided Pouly combination as in R28 I2 011, open at fixed shift]

Let t be an integer at least 3 and m an integer at least 4. Put
$$d=1/(mt),\qquad N=16mt\,2^t.$$
There are rational coefficients supported on positive odd $f\le N$ with $\sum c_f=0$ and $\sum|c_f|\le13$ giving the following simultaneous bounds for
$$g(s)=\sum c_f\cos(f\pi(1-2s)/4),\qquad h(s)=\operatorname{sgn}(1/2-s)g(s).$$
On every odd composite simplex of parts at least $1/t$ summing to one,
$$-23d/16\le Q_g=\tfrac12\sum_S(-1)^{|S|}h(x_S)\le-9d/16.$$
Also $0<g(0)<1$ and the odd reference integral is at least $1-23/(16m)\ge41/64$. Thus the R28 I2 011 uncapped criterion holds for every fixed finite t, with a t-dependent input. A noninteger cutoff can use its ceiling. The same proof with larger m takes the reference lower bound arbitrarily close to one.

## Create a strict margin at the empty and full subsets

On $0\le\theta\le\pi/2$ interpolate linearly between
$$ (0,0),\quad (\alpha,1-2/t),\quad(\beta,1-d),\quad(\pi/2,0),
\quad \alpha=\pi(1-2/t)/4,\quad \beta=\pi/4.$$
Extend the function F evenly and by $F(\theta+\pi)=-F(\theta)$. It is continuous. On every nonempty proper subset of every rough composite, its signed extension at $\theta=\pi(1-2x_S)/4$ is exactly $1-2x_S$. The complete alternating sum of this affine function vanishes since the constant and each coordinate sum vanish separately for length at least two. Only the two endpoints change. They contribute $-d$ together after division by two at odd length. This is why the gap in subset sums suffices.

## Make the coefficients rational

Only odd cosines occur. Direct integration on the three intervals gives
$$a_f=\frac{4}{\pi^2 f^2}\big[-4+2td\cos(f\alpha)+(8-(2t+4)d)\cos(f\beta)\big].$$
Indeed the three slopes times $\pi$ are $4,4-2td,-4+4d$ and $\cos(f\pi/2)=0$. Hence $|a_f|<6/f^2$. The absolutely convergent series represents F. For completeness, the difference from its sum is continuous with all Fourier coefficients zero. Its convolutions with $|\sum_{j=0}^{n-1}e^{iju}|^2/n$ vanish. These kernels have normalized integral one, are nonnegative and are uniformly $O(1/n)$ outside every neighborhood of zero. Uniform continuity then forces the difference to vanish.

For each retained frequency choose an integer $b_f$ with $|b_f/N^2-a_f|\le1/N^2$. For instance approximate $N^2a_f$ by a rational within $1/4$ and round that rational to a nearest integer. Take $c_f=b_f/N^2$ and subtract the sum of all these coefficients from $c_1$. The truncation error is at most $6/N$ by integral comparison. Rounding costs at most $1/N$. Since $F(0)=0$, the final correction has magnitude at most $7/N$. Thus the uniform error is at most $14/N$, the coefficient sum is exactly zero and the absolute sum is at most $6(1+1)+8/N<13$.

For length $k\le t$ the error after the alternating sum is at most $2^{k-1}14/N\le7d/16$. This proves the odd composite bounds and gives $1-23d/16\le g(0)\le1-9d/16$ at the singleton. The even cancellation uses the 011 half-sum identity with the same coefficients and zero at the midpoint.

## Reference price and scope

In the normalization of 011 the singleton has mass one. Total reference mass is at most t. Indeed $M(v)=\sum_k m_k(v)=1+\int_1^{v-1} M(w)\,dw/w$ with the integral zero up to 2, by selecting a part with probability equal to its share of the total. Induction on unit intervals gives $M(v)\le v$ for $v\ge1$. Each unit of odd mass loses at most $23d/16$ relative to the exact prime indicator, proving the stated bound. Under the 011 hypotheses the resulting prime floor is at least
$$(1-23/(16m)-\varepsilon/2)/g(0)$$
for an upper error $\varepsilon$ on the one-sided combination. For example a simultaneous absolute error $\eta$ on those modes gives $\varepsilon\le13\eta$. There is no proof of these arithmetic inputs here.

This existence proof does not optimize sparsity. For m=4 the cutoff is $64t2^t$. It is consistent with 013's obstruction for a single fixed polynomial at all lengths. The verifier r28_depress.py checks scalar margins only, without enumerating the polynomial. The --red multiplier 7 exhausts the strict margin of this error estimate. Conf2Round28/FractionalPath.lean, namespace Conf2Round28.DepressedTent, checks the numerator inequality and scalar deductions. Fourier convergence, the composite identity and the reference comparison are the paper arguments above.
