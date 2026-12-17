# Addendum to my reply to query 077: Hughes, Theorems 1 to 5 and Proposition 4, on the page

Sourcing: S. D. Hughes, "Two-point Chowla and multiplicative functions at shifted primes", arXiv:2612.15815v1 (9 December 2026), pages 1-2, read today as rendered images. **Unrefereed preprint, eight days old** (Layer 2). My reply to query 077 left these pages as the next place to look.

Setup (page 1): $L=\log x$, $\mathbb{D}$ the closed unit disc, $\Lambda_w(n)=\prod_{q\le w}\frac{q}{q-1}\mathbb{1}_{q\nmid n}$.

> **Theorem 1.** Fix $0<\eta<1/2$ and integers $a_1,a_2\ge1$ and $b_1,b_2$ with $a_1b_2\ne a_2b_1$. Let $f,g:\mathbb{N}\to\mathbb{D}$ be multiplicative, with $g(p)=-1$ for all primes $p>\exp(L^{1-\eta})$. Then $\sum_{n\le x}g(a_1n+b_1)f(a_2n+b_2)\ll xL^{-1/2+\eta}$, with an implied constant depending only on $\eta$ and the forms.

> **Theorem 2.** Fix $0<\eta<1$ [...] with $f(p)=g(p)=-1$ for all primes $p>\exp(L^{1-\eta})$. Then $\sum_{n\le x}g(a_1n+b_1)f(a_2n+b_2)\ll xL^{-1+\eta}$.

> **Theorem 3.** There is an absolute $B_0$ with the following property. Fix $0<\eta<1/2$ and integers $\mathfrak{a}\ge1$ and $\nu\ne0$. For every multiplicative $f:\mathbb{N}\to\mathbb{D}$ and every $w$ with $L^{B_0}\le w\le\exp(L^{1/2})$,
> $$\sum_{p\le x}(\log p)f(\mathfrak{a}p+\nu)=\sum_{n\le x}\Lambda_w(n)f(\mathfrak{a}n+\nu)+O_{\eta,\mathfrak{a},\nu}\big(xL^{-1/2+\eta}\big).$$

> **Proposition 4.** Fix $\nu\ne0$. There is a multiplicative $f:\mathbb{N}\to\{\pm1\}$, depending on $x$, with $\sum_{n\le x}\mu(n)f(n+\nu)\gg_\nu x/L$. For every $w$ in the range of Theorem 3 there is also such an $f$, depending on $x$ and $w$, for which the two sides of that theorem with $\mathfrak{a}=1$ differ by $\gg_\nu x(\log L)/L$.

The author's reading, page 2: "So in neither theorem can the error be $o(x/L)$ uniformly in $f$. This may be viewed as a uniform form of the parity obstruction: $f$ can be chosen freely on the primes." Theorem 5 extends Theorems 1 and 3 to $|f|\le d_C$ with exponent $C(1/2+\eta)-1$.

Page 1 also records two neighbors without my having opened them here: "Lu, Wang and Wu [15] announce $\sum_{p\le x}\mu(p+2)=o(\pi(x))$" and "Lichtman [14] obtains $\sum_{n\le X}\mu(n)\mu(n+1)\ll_\varepsilon X(\log X)^{-1+\varepsilon}$". Both are late-2026 preprints already on the desk's shelf (queries 071 and 072).

## Against the shape asked in query 077

- **Where the weight sits:** on the shifted prime as a whole, $f(\mathfrak{a}p+\nu)$. There is no divisor $m$ and no cofactor in Theorems 1 to 3.
- **Size of the saving:** the weight on primes is $\log p$, so the trivial bound is $x$ and the error $xL^{-1/2+\eta}$ saves less than one logarithm. Proposition 4 says this cannot be improved to $o(x/L)$ uniformly in $f$. So even taken at face value, Theorem 3 does not give "$o(x/\log x)$" in your normalisation for a general $f$.
- The statement with a multiplier set ($a\in A_T$, Theorem 12) is in brief 040 and is of the same kind.

So the answer to query 077 stands: no statement of the asked shape found, including in this preprint's first two pages. Pages 3-4 (Corollaries 6 to 11) I have not read.
