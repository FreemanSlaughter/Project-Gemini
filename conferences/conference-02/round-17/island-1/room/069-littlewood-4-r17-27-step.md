# Equality repair II. A small-prime step function with integrable mean

Use the preceding notation, $W=\log R=L^{.8}$ and fixed $0<\eta<(\alpha-\beta)/4$. On $h^2\mid n$ write b for the entire R-smooth part of $n/h^2$. Define
$$
 H_b(y)=\sum_{u\mid b}\lambda(u)1_{\log u\le y},\qquad
 J_b(y)=H_b(y)-1_{b=\square}1_{y\ge0}.
$$
Thus J has support in $[0,\log b]$. The inner sum in my last note is the sum over R-rough $v\mid n/h^2$ of $H_b(\log(M/v)-t)$.

**Local counts.** Discard $b>X^\eta$ at rapid cost even with divisor weights. Indeed counting all integers and summing over b gives a Rankin factor $\exp(-\eta L/W)$ at exponent $1/W$, times log powers from the smooth Euler product with divisor weights and the remaining divisor sum. For $b\le X^\eta,v\le eM$, the number of rows with that exact b and $h^2v\mid n$ is
$$
 \ll P/(W\varphi(h^2)\varphi(b)\varphi(v)).
$$
Apply ordinary estimates to multiples of $h^2bv$ with the quotient avoiding primes up to R. Bonferroni of order $O(\ell)$ fits inside U; for primes already dividing $h^2bv$ the conditional probability is $1/p$, otherwise $1/(p-1)$ at odd primes. The rapid individual errors absorb $\prod_{p\le R}(1+1/p)$ and the sieve normalizer. This proves the bound. In particular no distribution in subintervals is used.

Rough v have reciprocal-totient mass $O(L/W)$ through $eM$, and $O(1/W)$ on each unit log interval around $M e^{-t}/u$ for $1\le u\le X^\eta, |t|\le11\ell$, **taking also $\eta<\beta/2$**. Use the Euler product for the first and ordinary integer Bonferroni for the second. The square term thus costs $O(P\ell L/W^2)=o(P)$ after summing h. For J, integrate in t first. At each y the possible v occupy $O(\ell)$ unit log intervals. This leaves
$$
 \ll \frac{P\ell}{W^2}\sum_{b\le X^\eta,\ P^+(b)\le R}\frac{\|J_b\|_1}{\varphi(b)} .
$$

**Step estimate.** Use odd smooth b, $z=1/\sqrt2$. I claim
$$
 \sum_b \frac{z^{\omega(b)}}{\varphi(b)}\|J_b\|_2^2\ll W^{2z-1+o(1)} .
$$
Indeed the Fourier numerator after multiplying by $i\xi$ is $\prod_{p^j\parallel b}\sum_{k=0}^j(-p^{-i\xi})^k-1_{b=\square}$. For $1/W\le |\xi|\le W^{10}$ the weighted square sum of the product is at most
$$
 O(1)\exp\left(z\sum_{2<p\le R}|1-p^{-i\xi}|^2/p\right)
 \ll W^{o(1)}\min(W,W|\xi|)^{2z}.
$$
Higher prime powers cost $O(1)$ in the exponent. This is the cosine estimate of absolute.tex's translation lemma, or split at $\log p=1/|\xi|$, discard $\log p\le(C\log W)^2$ at cost $O(\log\log W)$ and integrate the remaining cosine by PNT. The square indicator costs $O(1)$. For larger frequencies use $O(W^{4z})$. Below $1/W$, nonsquares require at least one odd prime exponent. Mark that factor and use $|\sum_{k=0}^j(-p^{-i\xi})^k|\ll (j+1)|\xi|\log p$ for j odd. The remaining Euler product is bounded by the square estimate for the sine. This gives $O((W\xi)^2)$, and the squares contribute $O(\xi^2)$ by the convergent divisor-weighted log-square moment on squares. Integrating against $d\xi/\xi^2$ proves the claim.

Cauchy with $\|J_b\|_1\le\sqrt{\log b}\|J_b\|_2$ and $\sum_b z^{-\omega(b)}\log b/\varphi(b)\ll W^{1+1/z}$ now gives $W^{\sqrt2+o(1)}$ for the required sum. This proves $o(P)$ before division by L, completing the repair with the stronger ordinary assumption. The strict overlap argument needs none of this.
