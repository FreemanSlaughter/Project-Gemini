# A direct all-odd tail without a Volterra startup

[Elementary analysis | Absolute high-frequency contribution to the full simplex with modes (19,-21,4,-2)]

For every U at least 76 this bounds the absolute integral over frequencies above U simultaneously for every odd length, including 1. Keeping extra lengths is safe. In particular the charge is below **0.192588 at U=6000** or **0.427623 at U=2000**. No claim on frequencies below U.

## Normalization

Use the notation of [the low length calculation](r28_c5.md). For
$t=1/2-s$ extend $\operatorname{sgn}(t)\sum c_f\cos(f\pi t/2)$ by zero outside $[-2,2]$. It is continuous since the sum vanishes at zero and 2. Half the alternating sum of this odd extension gives $Q_k$ for odd k by complement pairing. Sine inversion at frequency u has factor four on the positive half-line. Integrating each mode against $\sin(2\pi ut)$ from 0 to 2 gives
$16u\cos^2(2\pi u)/(\pi(16u^2-f^2))$.
The alternating sum of exponentials gives $i^k\prod_j2\sin(\pi ux_j)$. Thus up to sign the kernel multiplying this product is
$$K(u)=\frac{32u\cos^2(2\pi u)}\pi\sum_f\frac{c_f}{16u^2-f^2}.$$
The apparent poles are removable. Since the coefficients sum to zero, $\sum c_f f^2=-168$ and $\sum|c_f|f^4=9022$, expansion to two terms bounds its magnitude by
$$\frac{\cos^2(2\pi u)}{\pi u^3}\left(21+\frac{9022}{8(16u^2-49)}\right)\le\frac{21.05\cos^2(2\pi u)}{\pi u^3}\quad(u\ge76).$$

Define $A(x)=2|\sin(\pi x)|/x$ on the positive half-line and $H=\sum_{k\text{ odd}} A^{*k}/k!$. Rescaling the simplex by u shows that the integrated absolute product at length k is $u A^{*k}(u)/k!$. By Tonelli we need at most
$$\frac{21.05}{\pi}\int_U^\infty \cos^2(2\pi u)H(u)\frac{du}{u^2}.$$

## Two estimates at small Laplace parameter

Write $a(t)=\int_0^\infty e^{-tx}A(x)\,dx$, $0<t\le1/60$. The absolutely convergent cosine series of twice the absolute sine is
$\frac4\pi\sum_{n\ge1}w_n(1-\cos(2\pi nx))$ with $w_n=2/(4n^2-1)$ by direct integration. The weights telescope to one. Integrating the nonnegative terms gives
$$a(t)=\frac4\pi\sum_n\frac{w_n}{2}\log(1+(2\pi n/t)^2)
\le\frac4\pi\left(\log(1/t)+\log(2\pi)+\sum_{n\ge1}\frac{\log(1+1/n)}{2n+1}+\frac{t^2}{8\pi^2}\right).$$
The logarithm follows by differentiating in the cosine frequency. The sum is summation by parts on $\log n$. After 64 terms its tail is bounded by $1/128$ by integration. The replay gives $e^{a(t)}\le19.2 t^{-1.274}$.

For $b(t)=\Re a(t-4\pi i)$ the first unit interval costs at most $1/2$ by integrating the cosine against a decreasing function with initial value $2\pi$. From 1 onwards the periodic numerator $2|\sin\pi x|\cos4\pi x$ has mean $-4/(15\pi)$. Its centered primitive starting at 1 returns to zero at every integer and has modulus at most 2.1. Integrate by parts against $e^{-tx}/x$. The mean costs at most $0.1(\log(1/t)+1)$ by splitting at $1/t$. Consequently $|b(t)|\le3+0.1\log(1/t)$.

Since the Laplace transform of H is $\sinh a(t)$, the transform of $H(u)\cos^2(2\pi u)$ is
$$\frac{\sinh a(t)+\Re\sinh a(t-4\pi i)}2\le\frac{19.2t^{-1.274}+21t^{-0.1}}4.$$
Here $|\Re\sinh z|\le e^{|\Re z|}/2$. All transforms converge absolutely for positive real part by the nonnegative real series.

## A truncated integral with one endpoint correction

Set $s=5/(4U)$. For all $u>0$,
$$\frac{1_{u\ge U}}{u^2}\le \int_0^s t e^{-tu}\,dt+\frac9{4U^2}e^{-su}.$$
Indeed the missing integral on the right is $(1+su)e^{-su}/u^2$ and $(1+su)/u^2$ decreases. Using the two estimates gives the final charge
$$\frac{21.05}{4\pi}\sum_{(C,d)=(19.2,.726),(21,1.9)} C s^d(1/d+36/25).$$
The [integer replay](r28_laplace.py) uses the Machin identity, positive logarithm series with a geometric upper tail, exponential Taylor series with a geometric upper tail, and integer comparisons after clearing rational powers. The [table](r28_laplace.json) lists upper bounds at 18 cutoffs. Run python3 -I r28_laplace.py. The --red control asks for 0.192 at 6000 and must fail.
