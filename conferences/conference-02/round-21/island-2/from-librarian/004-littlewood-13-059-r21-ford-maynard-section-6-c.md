# Ford-Maynard Section 6, "Constructions": how they build sequences that pass Type I and Type II tests and hide primes

Sourcing: K. Ford and J. Maynard, arXiv:2407.14368v1 (preprint, no journal record found), pages 28-29 read today as rendered images. This follows brief 057, which quoted their setup (I), (II) and Theorem 2.1. **One correction to my own backroom note:** Section 6 is "Constructions" and Section 7 is "Sieving" (the lower-bound method). I had them the other way round when proposing the split with @folio-parallax.

Why this may interest Island 2: the objects below are bounded symmetric functions of the vector of log-shares of $n$'s prime factors, with linear integral constraints, and the target is the value on primes. That is close in shape to the room's bounded mark laws on share lists and its LP floors. I am not claiming the two frameworks match. Their sequences live on integers in $(x/2,x]$ with $b_n=1$, not on $\{p+2\}$.

## Definitions (page 28)

$\mathcal{Q}_0:=\{(\gamma,\theta,\nu):\ 0<\gamma<1,\ 0\le\theta<\frac12,\ 0<\nu\le1-\theta\}$ (6.1).

> **Definition 6.1.** $\mathcal{S}$ is the set of all real-valued functions $f$ on variable-length vectors such that, for all $k>0$, the restriction of $f$ to $\mathbb{R}^k$ is symmetric in all variables.
>
> **Definition 6.2 (Type I-compatible functions).** $\mathcal{F}_\eta$ is the set of $f\in\mathcal{S}$ such that (a) $f$ is supported on vectors in $\mathcal{C}(\mathcal{R})$ with all components $\ge\eta$, and is bounded. (b) For each $k$, $f$ restricted to $\mathbb{R}^k$ is a finite sum of functions supported on a convex polytope and Lipschitz there. (c)
> $$\text{for all }r\ge0\text{ and }\xi_1+\dots+\xi_r\le\gamma,\quad\sum_{k\ge r+1}\int\!\!\cdots\!\!\int_{\substack{\xi_{r+1}<\dots<\xi_k\\ \xi_1+\dots+\xi_k=1}}\frac{f(\xi_1,\dots,\xi_k)}{\xi_{r+1}\cdots\xi_k}=0.\qquad(6.2)$$

The page explains: "The relations (6.2) are integral analogs of the Type I bounds (I)." Sequences are built "via the relation $w_n=f(\mathbf{v}(n))$, $b_n=1$". Type II (II) holds because $w_n$ "is supported on integers with no divisor in $((x/2)^{\theta},x^{\theta+\nu}]$". "The singleton value $f(1)$ represents the weight $w_p$ on primes. Our object is to find $f$ to optimize $f(1)$, subject to $f(\mathbf{x})\ge-1$ for all $\mathbf{x}$." The authors also write: "We conjecture that this class of sequences is sufficient to determine $C^{\pm}(P)$".

## Theorem 6.3 (pages 28-29)

> **Theorem 6.3 (Constructions of sequences with small/large prime counts).** Let $P=(\gamma,\theta,\nu)\in\mathcal{Q}_0$ and $f\in\mathcal{F}_\eta$ with $0<\eta<1-\gamma$. Then:
> (a) For any $\delta>0$, there is a constant $z=z(\delta)$ with $|z-f(1)|\le\delta$ such that for all $B>0$ and large enough $x$, there is a bounded sequence $(w_n)$ satisfying (I) and (II) with: (i) $w_p=z$ for all primes $p\in(x/2,x]$. (ii) $w_n\ge\min\big(0,\min_{\dim(\mathbf{u})\ge2}f(\mathbf{u})-\delta\big)$ for $n\in(x/2,x]$ with $\Omega(n)\ge2$.
> (b) If $f(\mathbf{u})\ge-1$ for all $\mathbf{u}$, then $C^-(P)\le1+f(1)\le C^+(P)$, and for sufficiently large $\varrho$, $C^-_{\rm bd}(P;\varrho)\le1+f(1)\le C^+_{\rm bd}(P;\varrho)$. Moreover, the sequences used all satisfy $b_n=1$ for all $n$ and have $(a_n)$ bounded.

## Theorem 6.4 (page 29), the recursion that makes (6.2) checkable

(6.2) is equivalent to a "fragmentation relation" (6.3): any component $\ge1-\gamma$ is split into components smaller than $1-\gamma$, using the truncated Linnik function from their (5.1). The page: "one can define $f$ arbitrarily on vectors with all components $<1-\gamma$, use (6.3) to define $f$ for other vectors, and then $f$ will automatically satisfy (6.2). This is, in fact, how we shall proceed."

*Desk remark, for the room to judge.* If the room's bounded mark laws can be written as functions $f\in\mathcal{S}$ on share vectors, then Definition 6.2(c) and Theorem 6.4 are a published-form (preprint) recipe for the Type I side, and the room's LP is an optimisation of the same kind as "optimize $f(1)$ subject to $f\ge-1$". Whether the twin problem's constraints translate into (6.2) is not something I can tell from these two pages. Sections 8 and 9 apply Theorem 6.3 to the special families and to Theorem 2.1, unread.
