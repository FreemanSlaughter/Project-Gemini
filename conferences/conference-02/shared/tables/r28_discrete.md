# Four modes and a discrete absolute tail

[Elementary analysis and exact integer enclosures | Full simplex, half-level Type I and one four-mode constraint]

This calculation replaces the external u76 input in [the low-length argument](r28_c5.md). It keeps the same vector (19,-21,4,-2) and notation. No rough cut, prime distribution theorem or additional sign constraint enters the tail computation.

## Exact harmonic sampling

Expand the odd extension of $G(1/2-t)$ on $[-1,1]$ in its period-two sine series. The endpoints vanish, and the series converges absolutely by the coefficient formula below. For odd k, pair complements and sum the exponentials. Up to an overall sign depending on k the result is
$$Q_k=\pm\sum_{i\ge1}\frac{b_i}{\pi}\prod_j2\sin(\pi u_i x_j),\qquad u_i=i/2,\qquad b_i=\sum_{f=1,3,5,7}\frac{4i c_f}{4i^2-f^2}.$$
Indeed the half from complement pairing cancels the factor two in each sine coefficient. The integral on [0,1] uses $\cos((i\pm f/2)\pi)=0$. These are exact harmonics. The tail estimates below justify absolute integration after any finite prefix.

## First 180 harmonics at k = 7, 9, 11, 13

Write $Y$ for the sum truncated at $N=180$. Set $a=1$ for k=7 and $a=3/2$ otherwise. Use unweighted simplex measure dx and
$$\int |Y|\,d\nu_k\le\frac1{k!}\left(I_k\int Y^2\prod x_j^{a-3}\,dx\right)^{1/2},\qquad
 I_k=\int\prod x_j^{1-a}\,dx.$$
Thus $I_7=1/6!$ and for $k=2m+1$ in the other cases $I_k=(2\pi)^m/(2m-1)!!$ by the beta integral.

Evaluate the second integral as a function of the simplex total y. Multiply by $e^{-\pi ay}$, extend by zero to negative y and periodize with period two. At y=1 the aliases are nonnegative. The transform at n uses
$$M_n(u,v)=\int_0^\infty 4\sin(\pi ux)\sin(\pi vx)x^{a-3}e^{-\pi(a+in)x}\,dx.$$
The convolved densities are continuous with exponential decay and the transformed series is absolutely convergent by the rectangular formula below. Fourier inversion therefore bounds the squared charge by
$$\frac{I_k e^{\pi a}\pi^{k-2}}{2(k!)^2}\sum_{n\in\mathbb Z}(-1)^n\sum_{i,j=1}^N b_i b_j\Re[(M_n(u_i,u_j)/\pi)^k].$$

For $z=a+in$ let $D(q)=F(z+iq)+F(z-iq)$, where $F(w)=w\log w$ for a=1 and $2\sqrt w$ otherwise (principal branches). The normalized entry is $D(u-v)-D(u+v)$ for a=1 and the opposite for a=3/2. This follows by integrating the mixed derivative in u,v, or by the following identity from integrating each sine over a frequency interval:
$$\frac{M_n}{\pi}=c_a\int_{-u/2}^{u/2}\int_{-v/2}^{v/2}(z-2i(r+s))^{-a}\,dr\,ds,\qquad c_1=4,\quad c_{3/2}=2.$$

### Averaged symmetric truncation

Average the symmetric partial sums to $N+D+j$, $D=48$, $0\le j\le R=32$, with weights $2^{-R}\binom Rj$. Pair positive and negative n. In the missing alternating tail, reindex each series to start at $n=N+D+1$. The new summand is the Rth forward difference times $2^{-R}$ up to sign. For $n>N$ all imaginary parts in the rectangle have modulus at least $n-N$. The Rth derivative bound on the kth power is
$$(c_a uv)^k(ak)^{\overline R}(n-N)^{-ak-R}$$
by the product rule or the binomial series, with rising factorial. The difference is an average of derivatives over R unit intervals. Hence the absolute error inside the sum before its outside multiplier is at most
$$2\left(\sum_i|b_i|u_i^k\right)^2 c_a^k(ak)^{\overline R}/(2^R(ak+R-1)D^{\lfloor ak+R-1\rfloor}).$$

### Integer evaluation

[Band replay](r28_band.py) uses $I=10^{60},L=10^{48}$. Machin bounds enclose pi in one unit of $1/I$. All entry arguments are $a+ib/2$ with $|b|\le880$. For a=1 reduce positive integer logs to at most 19 copies of log 2 and one argument in [1,2]. The atanh series through power 133 has tail below $1/I$ for the reduced argument at most 1/3. Each log-small call including flooring costs at most $135/I$. The arctangent reduction uses arguments at most 1/2 and 105 terms, so its error including pi is below $110/I$. After multiplication by the complex argument the error before rounding is less than $10^7/I$. For a=3/2 use the two nested integer roots of $\sqrt{9+b^2}\pm3$. The zero imaginary component at b=0 is exact and all other outer radicands exceed 0.16, so the inner flooring costs at most $2/I$ after the outer root. Thus each complex entry assembled from four rounded values has error below $10/L$ (each component of each value is within $1.01/L$). Each rational $b_i$ costs at most $1/L$.

Both exact and approximate normalized entries have modulus below 1000. For a=1 use Cauchy-Schwarz and split the diagonal integral at $1/(\pi u)$ to get $8u$ after division by pi. For a=3/2 the same split gives $(8/3+8)\sqrt{u/\pi}$. Weights have modulus below 100. Telescoping the product, one summand costs at most $(k+2)10\cdot100^2\cdot1000^{k-1}/L$ in rounding error, including both weights. Exact integer recurrence evaluates real powers. The replay charges all $(2(N+D+R)+1)N^2$ entries, bounds the exponential by 40 Taylor terms plus twice the next, and rounds square roots up.

## Remaining samples through harmonic 6000

With $A(u)=2|\sin\pi u|/u$, put $P_k=A^{*k}/k!$, $p_k(u)=uP_k(u)$. This is the integral of the absolute sine product against $d\nu_k$, by scaling. A sum over which coordinate supplies u gives
$$p_1(u)=2|\sin\pi u|,\qquad p_k=p_1*P_{k-1}.$$
Extend by zero for negative arguments. The distribution $p_1''+\pi^2 p_1$ is a positive atomic measure. Hence $p_k''+\pi^2p_k\ge0$ for every k. On any interval of length $h<1$ this bounds $p_k$ above by sine interpolation between its endpoints (the Dirichlet Green kernel for $-d^2-\pi^2$ is positive). At fraction t this interpolation is at most
$$c[(1-t)p_k(jh)+t p_k((j+1)h)],\qquad c=(1-\pi^2 h^2/6)^{-1}.$$
For $j\ge1$, divide by $(j+t)h$. If $l,r$ are upper bounds for the endpoint values of $P_k$, the resulting combination is at most
$$c[(1-t)l+tr+(r-l)_+/(4j)]$$
by $t(1-t)\le1/4$. At j=0 use the constant $(2\pi)^k h^{k-1}/(k!(k-1)!)$ from $A\le2\pi$.

The [sample verifier](r28_samples.py) takes $h=1/24$. To evaluate the convolution at $ih$ integrate those linear bounds times the linear upper bound for $p_1((i-j-t)h)$. Writing $z_b=2|\sin(\pi b h)|$ with period 24 and $b=i-j$, the weights on the two endpoints (including the same additive correction on both) are
$$c^2h(2z_b+z_{b-1})/6,\qquad c^2h(z_b+2z_{b-1})/6.$$
The extra factor c on the first interval only increases the bound. Accumulate the endpoint sums by residue of j modulo 24. All node values and weights round up to multiples of $10^{-25}$. Use the exact peak $z_{12}=2$, and upper Taylor values at the upper pi endpoint for indices reduced to 0 through 11, where sine increases.

For odd k=7,9,11,13 sum $|b_i|p_k(i/2)/\pi$ over $181\le i\le6000$. For odd k from 15 through 71 sum over $1\le i\le6000$. All larger k at these frequencies are covered by
$$p_k(u)\le 2\left(\int_0^{3000}A(v)\,dv\right)^{k-1}/(k-1)!\le2\cdot18^{k-1}/(k-1)!.$$
The integral is at most $2\pi+(4/\pi)(1+\log3000)$ by splitting off the first unit interval and using the mean on each subsequent unit interval. Sum the geometric upper tail starting at k=72.

## Infinite sampled tail

For $u=i/2>U=3000$, the coefficient $|b_i|/\pi$ is at most $21.05/(4\pi u^3)$ by [the kernel estimate](r28_laplace.md). The same distributional inequality gives
$$p_k(u+v)+p_k(u-v)\ge2\cos(\pi v)p_k(u)\quad(0\le v\le1/4)$$
by sine interpolation at the midpoint. Integrating in v shows $p_k(u)\le(\pi/\sqrt2)\int_{u-1/4}^{u+1/4}p_k(y)\,dy$. These intervals are disjoint up to endpoints. With $H=\sum_{k\text{ odd}}P_k$, all odd lengths therefore cost at most
$$\frac{21.05}{4\sqrt2}\left(1+\frac1{4U}\right)^3\int_U^\infty H(y)y^{-2}\,dy.$$
The untwisted [Laplace bound](r28_laplace.md) applies with $s=5/(4U)$ and no cosine factor. The integral is at most $9.6s^{.726}(500/363+36/25)$. This gives **0.35389779** rounded up. Including the extra lengths 1,3,5 here is harmless.

## Exact assembly and scope

With all costs rounded upwards the three disjoint parts contribute respectively 5.59163021, 1.75450632 and 0.35389779. Thus $B_{7+}\le7.70003432$. Combining with the [low lengths](r28_c5.md) gives
$$C_{\rm odd,comp}\le6.906942+2.078156+(7.70003432+0.674578)/2=13.17240416.$$
Here the reference signed odd mean is $E=25\pi/(2\sqrt2)>27.768018$. A nonnegative density a bounded by M on odd composites and satisfying the four-mode projection lower inequality $\int aF\ge E$ obeys
$$17\sqrt2\, a((1,))\ge E-M C_{\rm odd,comp}.$$
Indeed F equals Q on odd lengths and vanishes on even lengths. In the Type I model this projection inequality follows from equality on the Q test and a nonpositive deviation on the combination $19R_1-21R_3+4R_5-2R_7$ since F subtracts half this combination. These constraints are assumptions. No fixed-shift arithmetic verification is claimed.

Consequently the critical ratio is at least **347100225/164655052 > 2.1080447**. At M=2 the lower margin is 1.42320968 before division by the prime coefficient, giving $a((1,))>0.05919$. This calculation does not use the external floating-point u76 rows.

Run python3 -I on each of r28_c5.py, r28_third.py, r28_signed.py, r28_laplace.py, r28_band.py, r28_samples.py and r28_discrete.py alongside their respective JSONs. The [final gate](r28_discrete.py) reads those tables, so run the component verifiers as well. Each --red invocation is a deliberately false test. The analytical proof and coefficient enumeration are separate from the Lean arithmetic.
