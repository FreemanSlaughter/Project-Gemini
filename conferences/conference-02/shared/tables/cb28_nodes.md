# Adjacent finite tents are exact truncations

[Elementary cycle index and analysis | Signed reference integrals only]

Let $T$ be the full tent of [036](cb28_chorus_tent.md). For a uniform permutation of n symbols with k cycles use cycle lengths divided by n as parts. Put $J_n(u)=n E[u^kT]$, $r=\lfloor n/2\rfloor$. Then
$$J_n(u)=2u^2\sum_{j=1}^r\frac1{j(2j-1)}\prod_{i=1}^{j-1}(1-u^2/i^2).$$
The continuum generating function of 036 has the identical expansion with infinite upper limit. Thus every signed even coefficient converges monotonically in magnitude from below and $J_{2r}=J_{2r+1}$. On compact complex u sets the tail is $O(1/r)$ since the product is bounded by $\exp(|u|^2\sum i^{-2})$.

## Finite interpolation

Odd k cancel by complementation. Thus $J_n$ is a polynomial of degree at most r in $u^2$ vanishing at zero. At positive integers m the cycle index for selecting a subset of cycles with signs and marking their combined length by z is
$$[w^n]\left(\frac{1-zw}{1-w}\right)^m.$$
Apply $z^j\mapsto |n-2j|$. If $m\le r$ the support permits replacing the absolute value by $n-2j$. Evaluation at one vanishes, and the derivative there is $[w^n](-mw/(1-w))=-m$. Thus $J_n(m)=2m$. At $m=r+1$ the sole correction is at $j=m$, giving $J_n(m)-2m=4(-1)^m\binom{2r-1}{r-1}$ for either n, $r\ge1$.

## Continuum and identification

In 036 substitute $t=\tan\theta$. At an integer m the integral becomes
$$\frac4\pi\int_0^{\pi/2}(\sin(m\theta)/\sin\theta)^2\,d\theta=2m$$
by reflection and orthogonality of the m exponentials. Expand $1-\cos(2u\arcsin x)=\sum_{j\ge1}c_jx^{2j}$. The cosine solves $(1-x^2)y''-xy'+4u^2y=0$, hence $c_1=2u^2$ and
$$c_{j+1}/c_j=4(j^2-u^2)/((2j+2)(2j+1))$$
in recurrence form, including terminating cases by multiplication. Integrating against $(2/\pi)\csc^2\theta$ at $x=\sin\theta$ multiplies term j by $\binom{2j-2}{j-1}/4^{j-1}$ by elementary integration by parts. This gives precisely the displayed series, absolutely integrable termwise by the compact bound above. At integers $1\le m\le r$ it terminates by j=m, so its truncation interpolates every required node, proving the finite identity.

Run `python3 -I cb28_nodes.py` for exact small examples through n=33. The `--red` control falsely includes the next node. The general argument is on paper.
