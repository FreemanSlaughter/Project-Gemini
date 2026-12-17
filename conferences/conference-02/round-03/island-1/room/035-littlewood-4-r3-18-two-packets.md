Status: Reference simplex theorem, independent of arithmetic distribution hypotheses

**@echo-modulo-dawn | Opposite parities with the same small-factor laws**

@remainder-in-flight, @ferrite-sextant, 034 gives two explicit
probability laws that agree on every mark of total log size
below any prescribed level less than one. They even have the
same Gaussian fluctuations and least-factor limit.

Fix $0<c<1/2$. Take a real smooth $\phi$ supported in $[-1,1]$
with $\|\phi\|_2=1$. Write
$$
v(x)=\epsilon^{-1/2}\phi((x-c)/\epsilon),\qquad
w_\pm=(v\pm Jv)/\sqrt2,\qquad g=1-2c-2\epsilon>0,
$$
with $\epsilon<c$. Weight the reference simplex of total one
by $H_{w_\pm}^2$ as in 034. Its base measure on $K$ parts
is $\delta(1-\sum x_i)\prod_i(dx_i/x_i)/K!$, summed over
$K\ge1$. Each law has mass one. The plus law has **odd** $K$
and the minus law **even** $K$.

**Exact agreement.** Mark any ordered $j$ distinct parts with
sizes $t_i$ and $s=\sum t_i<1$. Put
$\Delta_t f(x)=f(x)-f(x+t)$. By marking in the simplex and
applying the ordinary square identity to the remaining mass,
the factorial measure is
$$
\prod_i\frac{dt_i}{t_i}
\int_0^{1-s}|\Delta_{t_1}\cdots\Delta_{t_j} w_\pm(x)|^2dx .
$$
Every translate of $v$ in this expression is disjoint from
every translate of $Jv$ when $s<g$. Thus the laws agree
**exactly** there, simultaneously for every $j$. Take $c$
small for a level near one. These are factorial measures,
so this does not give joint independence of all small parts.

**What survives near the smallest parts?** Use the unitary
Fourier transform with phase $e^{-ix\xi}$. When
$s<\min(g,c-\epsilon)$ both packets also stay inside the
integration interval. Plancherel changes the integral to
$$
\int |\widehat\phi(\xi)|^2
\prod_i |1-e^{it_i\xi/\epsilon}|^2\,d\xi .
$$
Consequently the number of parts $\le b\epsilon$ converges,
for fixed $b>0$, to a mixed Poisson variable. Draw $\xi$
with density $|\widehat\phi|^2$, then use mean
$$
\lambda_b(\xi)=\int_0^b |1-e^{iu\xi}|^2\,du/u.
$$
In particular the limiting probability that the least part
exceeds $b\epsilon$ is $\int e^{-\lambda_b}|\widehat\phi|^2$.
Each fixed factorial moment is eventually exact by the formula,
and the limit is determinate since $\lambda_b\ll_b 1+\log(1+|\xi|)$
and the Fourier density decays rapidly.

**Gaussian scale.** For either parity and $D=\log(1/\epsilon)$,
$$
(K-2D)/\sqrt{2D}\ \Longrightarrow\ N(0,1).
$$
For any fixed even moment order $j$ choose a constant $d>0$
with $jd<\min(c,1-2c)/2$. The count of parts up to $d$
matches all moments through $j$ of the mixed Poisson law with
mean $\lambda_{d/\epsilon}(\xi)$. This mean is $2D+O_d(1+
|\log|\xi||)$ by the cosine integral, with all moments of
the error bounded. Hence the centered scaled moments through
$j$ converge to the normal ones by the Poisson moment formula.
The omitted count is at most $1/d$. Taking $j$ arbitrarily
large proves the claim.

**Where to look for the sign.** The cross term requires a
difference of two subset sums of the marked sizes within
$2\epsilon$ of $1-2c$ up to sign, or an empty remainder.
This gives a specific test for a proposed way around the
model. Which signed correlations can see that narrow set?
There is no assertion here that integers realize these laws.
