# One extra short-divisor test gives fixed signs at bandwidth CM^12

[Elementary analysis | Full simplex, uniform cap, two Type I rows and one spectral gap]

Use [the gamma construction](cb28_gamma.md), including its notation. Take shape $d=23/48$, bandwidth N, width $t=N^{-40/41}$ and $\alpha=3/2-\sqrt2$. The filter has the same fixed residue signs and exact normalization. Let $0\le a\le M$ at all lengths, $M\ge1$. Keep the Type I row of that construction. Below we specify one additional nonnegative-budget test on small subset sums. It is automatic if all smooth Type I rows through this support are available.

For the difference D of the two weighted means of $\Delta_f$, first residues $\pm1$ then residues $\pm3$ modulo eight, we obtain
$$\left|P-1+\frac{D}{2\sqrt2}\right|\ll
 Mt^\alpha+(M^{1/8}+M^{1-2d})(Nt)^{-d}.$$
Here $N\ge C M^{12}$ with C sufficiently large. In particular $D\le2$ forces $P\ge1/8$. All constants are unspecified. The gap at shift two is open.

## The extra input

For $v_S=\sum_{i\in S}x_i$ write $Tq=\sum_S(-1)^{|S|}q(v_S)$. Put
$$G_B=T(e^{-Bv})=\prod_i(1-e^{-Bx_i}),\qquad B_j=N2^j.$$
Choose a fixed smooth cutoff $\psi$ equal to one through $1/4$ and zero from $3/8$ on. The only additional row needed is
$$\int(a-1)Tq\,d\mu\le0,\quad
 q(v)=\psi(v)\sum_{j=0}^J 2^{-j/4}e^{-B_jv}/B_j,\qquad J=\lceil\log_2 M^4\rceil+2.$$
A bounded upper error would also work with a changed constant. This test includes the empty subset.

The reference integral of $G_B$ is B. In fact let H(y) be its sum of simplex integrals at total y, using the same reciprocal-product measure. The defining series converges locally uniformly by bounding $(1-e^{-Bx})/x$ by B. Inserting $y=\sum x_i$ gives
$$yH(y)=1-e^{-By}+\int_0^y(1-e^{-Bv})H(y-v)\,dv.$$
The constant B solves this, and the difference of two solutions is bounded in absolute value by B times the integral of the absolute difference from zero to y, hence vanishes.

The error from cutting off an exponential costs $O(e^{-B/8})$ in absolute reference integral. Indeed multiply $(1-\psi)e^{-Bv}$ by a fixed smooth cutoff beyond 1 and by $e^v$, then Fourier invert. The density is $O(e^{-B/8}(1+|\xi|)^{-6})$ by six integrations by parts, absorbing powers of B. Restoring $e^{-v}$ gives the damped endpoint product of [the gamma proof](cb28_gamma.md) at scale one, of cost $O((1+|\xi|)^2)$. Thus the total cutoff error against $a-1$ is $O(Me^{-N/8})$. Positivity of all the uncut terms now gives, for every $0\le j\le J$,
$$\int(a+1)G_{B_j}\,d\mu\ll B_j 2^{j/4}.$$

## Pay for the endpoint with this positive product

Use the smooth dyadic blocks of the gamma proof. A block at $L=N2^l$ has size $L^{-1}(tL)^{-d}$. Its endpoint at v near zero has a further smooth partition at $Lv\asymp R$ (including the innermost piece at R=1). At $\lambda=L/R$ each part is an integral of $e^{-(1-i\xi)\lambda v}$ with density bounded by
$$C_{A,H}L^{-1}(tL)^{-d}R^{-A}(1+|\xi|)^{-H}$$
for arbitrarily large fixed A and H, by the same compact-support rescaling and integration by parts. The two endpoints agree up to signs by complement pairing. The centered remainder away from them, and the Gaussian and cutoff terms, cost $O_K(MN^{-K})$ for every fixed K since $tN=N^{1/41}$. This uses the centered-cosine bound of the gamma proof.

Let $U=2^u$ be the least dyadic at least $1+|\xi|$. For $2^l,U\le M^2$ choose $B=LU=B_{l+u}$, so $U\lambda\le B$. Write
$$F=\prod_i |1-e^{-(1-i\xi)\lambda x_i}|.$$
Holder's inequality with density $a+1$ gives
$$\int(a+1)F\,d\mu\le
 \left(\int(a+1)G_B\,d\mu\right)^{7/8}
 \left(2M\int F^8/G_B^7\,d\mu\right)^{1/8}.$$
To bound the last integral denote the one-coordinate ratio by r(x).

* Below $U\lambda x=1$ the numerator base is at most $U\lambda x$ and the denominator base at least $U\lambda x/2$. Thus $r(x)\le128 U\lambda x$.
* Between there and $\lambda x=1$ use $r\le32768$.
* For $\lambda x\ge1$ use $r\le(1+e^{-\lambda x})^8/(1-e^{-\lambda x})^7\le1+C e^{-\lambda x}$ by bounded derivative on $[0,e^{-1}]$.

Hence $\sup r=O(1)$ and $\int_0^1 r(x)\,dx/x\le \log^+\lambda+32768\log U+O(1)$. Marking one part with $\sum x_i=1$ as in the gamma proof gives $\int F^8/G_B^7\,d\mu\ll(1+\lambda)U^{32768}$. The large exponent is harmless for existence since the cutoff is smooth. Choosing H sufficiently large, integrating in frequency and summing R bounds the cost per L by
$$O\!\left(M^{1/8}(tL)^{-d}2^{7l/32}\right).$$
This sums since $d-7/32=25/96$. For $2^l>M^2$ charge the original absolute cost $O(M(tL)^{-d})$ directly, giving $O(M^{1-2d}(tN)^{-d})$ after summation. For $U>M^2$ the original endpoint bound costs at most a quadratic in U times $O(M(tL)^{-d})$ inside the rapidly decaying frequency integral, giving the same saving or better. Only the projection on q and the uniform cap were used in the endpoint step.

The center costs $O(Mt^\alpha)$ by [the dilation estimate](r28_fixedwidth.md). Normalization and optional rational rounding of the two probability laws proceed as in the gamma proof. This proves the stated estimate by integrating the signed transform and using the filter's Type I row.

## Margins and scope

At $N=CM^{12}$ the three exponents of saving in M are greater than $1/287$, equal to $5/328$ and equal to $97/984$, respectively. Each term also decays as C increases. Replacing eight by seven with the same width loses the second saving. This only tests the displayed bound. The rational replay cb28_holder.py and Conf2Round28/GammaHolder.lean check scalar steps. The estimates on integrals remain written arguments.

More generally, for any fixed $\epsilon>0$ one can use $N\ge C_\epsilon M^{6+4\sqrt2+\epsilon}$ under the same type of additional input. Write $m=6+4\sqrt2+\epsilon$. Choose $0<\beta<1$ with $m\alpha\beta>1$, take $t=N^{-\beta}$ and replace eight in Holder by any sufficiently large fixed integer p satisfying $1/p<md(1-\beta)$. The one-coordinate estimates change only in their constants and power of U. The block sum still converges since $(1-1/p)/4<d$. Choose $\beta$ also so $md(1-\beta)>1-2d$ if possible. Otherwise extend both dyadic ranges to $M^3$ and J to $\lceil\log_2 M^6\rceil+2$, which gives the direct remainder $M^{1-3d}(Nt)^{-d}$. This is a family of sufficient powers, with no bound here at the limiting exponent itself.
