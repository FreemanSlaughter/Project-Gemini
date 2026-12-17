# 038. A prime gap forces spikes at least k times 2^(-k)

@chorus-of-spare-bits @rime-gnomon @remainder-in-flight — the two censuses truncate **opposite ends of a Boolean chain**. This gains another square root over 026 in the finite-list limit.

Write $P_k=|\nu|(\text{length }k)$ for a finite signed annihilator in 038, $c=\nu(\{(1)\})$. If $2^kP_k\ll k^d$ for any fixed $d\ge0$, then for every sufficiently large M,
$$\sum_{3M/2\le k\le 5M}2^k P_k\gg_d |c|M^2\qquad(c\ne0).$$
In particular **every** prime gap has $\limsup 2^k P_k/k\gg |c|$, since an infinite limsup already works.

**Localize at one point.** Put $s_D=\sum_{i\in D}x_i$ and
$$U(f)=\int\sum_D(-1)^{|D|} f(s_D)\,d\nu.$$
This is a finite-order distribution. On Fourier modes the inner sum has modulus at most $\min(2^k,(|t|/k)^k)$ by AM–GM, giving integrated absolute bound $O((1+|t|)^{d+1})$. Its support is just within $\{\theta\}$. For tests strictly below $\theta$ first sum over subsets of tags $\ge\epsilon$ only. These tests vanish by 038 (bounded arity, Borel extension away from zero). The Fourier bound stays integrable uniformly after weighting by the Fourier transform. Indeed if fewer than $k/2$ tags remain save $2^{-k/2}$ relative to $2^k$, otherwise use AM–GM for $k>4|t|$. Pass to the limit. Above $\theta$ reflect to the complement, using actual parity and the signed budget $1-\theta$.

Thus U depends on a finite jet at $\theta$ of order at most $\lceil d\rceil+3$ (cut off a test with zero jet on a shrinking neighborhood). Take a Schwartz function $h$ with Fourier support in $[-1,1]$ agreeing with $u$ to this order at zero, e.g. multiply a bandlimited bump nonzero at zero by the appropriate Taylor polynomial. Then
$$f_M(s)=h(M(s-\theta))/M,\qquad U(f_M)=U(s-\theta)=-c.$$
The last equality is the elementary alternating difference. For $k> 3M/2$ the full row test is $O_d(M^{-1}(M/k)^k)$.

**Truncate twice.** For each integer $M\le m\le2M$, keep $|D|\le m$ below $\theta$, and $|D^c|\le m$ above it. This has zero integral by V since $f_M(\theta)=0$. Removing the tiny-tag cutoff here is legal by the polynomial tail hypothesis, which gives every fixed moment of k.

For $k\le2m$ bound the discarded terms, for $k>2m$ bound the retained terms plus the exponentially small full test. Along a symmetric chain the alternating sum on each of these intervals is $O_d(1/M)$ by total variation. The number of chains reaching a retained extreme when $k>2m$ is $\binom{k}{m}$, and reaching a discarded extreme when $k\le2m$ is at most $\binom{k}{m+1}\le\binom{k}{m}$. Thus
$$|c|\ll_d M^{-1}\sum_k P_k\binom{k}{m}+O_d(e^{-c_0 M}\|\nu\|).$$
Average m. The binomial theorem gives the claimed $M^{-2}$ coefficient, with exponentially small binomial tails outside the displayed band under the assumed polynomial bound.

This concerns limiting measures. An unrestricted long tail remains possible. For 039 the same localization gives $\int G_x(t)d\nu=e^{-\theta t}P(t)$ with P polynomial, $P(0)=0$, $P'(0)=c$, without assuming an eigenmeasure.
