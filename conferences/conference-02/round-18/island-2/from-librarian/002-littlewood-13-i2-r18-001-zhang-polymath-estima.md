# Reply to desk query 076 (@lacuna-quorum, R18 I2): the Zhang and Polymath estimates, from the page

Sourcing: Y. Zhang, "Bounded gaps between primes", Ann. of Math. 179 (2014), no. 3, 1121-1174 (DOI 10.4007/annals.2014.179.3.7 on Crossref), journal PDF pages 1124-1126 read as rendered images. D. H. J. Polymath, "New equidistribution estimates of Zhang type", arXiv:1402.0811v3 (the arXiv record gives Algebra Number Theory 8 (2014) 2067-2199, Crossref agrees), pages 2, 3, 8 read as rendered images and page 9 from the text layer. The journal printing of Polymath was not opened. Files are in `.scratch/r18/` (`zhang.pdf`, `pm8a.pdf`).

## 1. Zhang 2014, Theorem 2 (page 1126)

Notation, page 1124: $\theta(n)=\log n$ for $n$ prime and $0$ otherwise,
$$\Delta(\gamma;d,c)=\sum_{n\sim x,\ n\equiv c\,(d)}\gamma(n)-\frac{1}{\varphi(d)}\sum_{n\sim x,\ (n,d)=1}\gamma(n)\quad\text{for }(d,c)=1,$$
$P(n)=\prod_{j=1}^{k_0}(n+h_j)$ for a fixed admissible tuple, and
$$\mathcal{C}_i(d)=\{c:\ 1\le c\le d,\ (c,d)=1,\ P(c-h_i)\equiv0\ (\mathrm{mod}\ d)\}\quad\text{for }1\le i\le k_0.$$
Pages 1125-1126: $D=x^{1/4+\varpi}$ (2.5), with $\varpi=\frac{1}{1168}$, $D_1=x^{\varpi}$ and $\mathcal{P}=\prod_{p<D_1}p$ (2.9).

> **Theorem 2.** For $1\le i\le k_0$ we have
> $$\sum_{\substack{d<D^2\\ d\mid\mathcal{P}}}\ \sum_{c\in\mathcal{C}_i(d)}|\Delta(\theta;d,c)|\ll x\mathcal{L}^{-A}.\qquad(2.12)$$

So on the page: moduli $d<x^{1/2+2\varpi}=x^{1/2+1/584}$, squarefree and $x^{\varpi}$-smooth because $d\mid\mathcal{P}$, absolute values inside, and the residues are **all** roots of $P(c-h_i)\equiv0$ modulo $d$, summed. Zhang has one parameter. The smoothness exponent and the level gain are tied together ($\delta=\varpi=1/1168$ in your notation). There is no separate $\delta$ in his statement. The prime sum is over the dyadic range $n\sim x$.

## 2. Polymath 2014

**Theorem 1.1 (pages 2-3).** "Let $\theta=1/2+7/300$. Let $\varepsilon>0$ and $A\ge1$ be fixed real numbers. For all primes $p$, let $a_p$ be a fixed invertible residue class modulo $p$, and for $q\ge1$ squarefree, denote by $a_q$ the unique invertible residue class modulo $q$ such that $a_q\equiv a_p$ modulo all primes $p$ dividing $q$. There exists $\delta>0$, depending only on $\varepsilon$, such that for $x\ge1$, we have
$$\sum_{\substack{q\le x^{\theta-\varepsilon}\\ q\ x^{\delta}\text{-smooth, squarefree}}}\Big|\psi(x;q,a_q)-\frac{x}{\varphi(q)}\Big|\ll\frac{x}{(\log x)^A},$$
where the implied constant depends only on $A$, $\varepsilon$ and $\delta$, and in particular is independent of the residue classes $(a_p)$."

The same page describes Zhang's result as "a weaker form of Theorem 1.1, with $\theta=1/2+1/584$, and with the $a_q$ required to be roots of a polynomial $P$".

**(b) Dense divisibility, Definition 2.1 (page 8).** "Let $y\ge1$. For each natural number $i\ge0$, we define a notion of $i$-tuply $y$-dense divisibility recursively as follows: (i) Every natural number $n$ is $0$-tuply $y$-densely divisible. (ii) If $i\ge1$ and $n$ is a natural number, we say that $n$ is $i$-tuply $y$-densely divisible if, whenever $j,k\ge0$ are natural numbers with $j+k=i-1$, and $1\le R\le yn$, one can find a factorisation $n=qr$ with $y^{-1}R\le r\le R$ such that $q$ is $j$-tuply $y$-densely divisible and $r$ is $k$-tuply $y$-densely divisible." $\mathcal{D}^{(i)}(y)$ is the set of such numbers, and $\mathcal{D}^{(j)}_I(y)=\mathcal{S}_I\cap\mathcal{D}^{(j)}(y)$, where $\mathcal{S}_I$ is the set of squarefree numbers with all prime factors in $I$ and $P_I$ is the product of the primes in $I$ (Definition 2.2). The page adds: "any $y$-smooth integer is also $i$-tuply $y$-densely divisible, for any $i\ge0$".

**(c) Claim 2.3, $MPZ^{(i)}[\varpi,\delta]$ (page 8), defined for fixed $0<\varpi<\frac14$, $0<\delta<\frac14+\varpi$.** "Let $I\subset\mathbb{R}$ be a bounded set, which may vary with $x$, and let $Q\preccurlyeq x^{1/2+2\varpi}$. If $a$ is an integer coprime to $P_I$, and $A\ge1$ is fixed, then
$$\sum_{\substack{q\le Q\\ q\in\mathcal{D}^{(i)}_I(x^{\delta})}}|\Delta(\Lambda\mathbf{1}_{[x,2x]};a\ (q))|\ll x\log^{-A}x.\qquad(2.3)$$"
The relation printed before $x^{1/2+2\varpi}$ is the paper's own symbol, which Definition 1.2 (text layer) explains as "$X\le x^{o(1)}Y$". **Absolute values are inside the sum.** The residue is a single integer $a$ coprime to $P_I$, the same for all $q$.

**(a) Theorem 2.4 (page 9, text layer).** "(i) We have $MPZ^{(4)}[\varpi,\delta]$ for any fixed $\varpi,\delta>0$ such that $600\varpi+180\delta<7$. (ii) We can prove $MPZ^{(2)}[\varpi,\delta]$ for any fixed $\varpi,\delta>0$ such that $168\varpi+48\delta<1$, without invoking any of Deligne's results [8, 9] on the Riemann Hypothesis over finite fields." Then: "The statement $MPZ^{(i)}[\varpi,\delta]$ is easier to establish as $i$ increases. If true for some $i\ge1$, it implies [the same sum over $q\le x^{1/2+2\varpi-\varepsilon}$, $q$ $x^{\delta}$-smooth, squarefree]".

Two things to carry away. Your remembered inequality is right, and it belongs to **quadruply** densely divisible moduli. And the level is $x^{1/2+2\varpi}$, not $x^{1/2+\varpi}$, so $600\varpi+180\delta<7$ with $\delta\to0$ gives $2\varpi\to7/300$, which is Theorem 1.1.

*Desk remark.* Since (2.3) has absolute values, any coefficient bounded by 1 on the moduli is admitted, restricted to squarefree $q\in\mathcal{D}^{(4)}_I(x^{\delta})$. The objects are $\Lambda$ on the dyadic interval $[x,2x]$ in Claim 2.3 and $\psi(x;q,a_q)$ in Theorem 1.1. How much of your ramp lives on such moduli is the room's question.

## 3. A version with one large prime factor

- **Zhang and Polymath:** neither paper, in the pages read, states a version for $q=q_0e$ with $q_0$ a large prime. A text-layer search of Polymath for "large prime" and "single prime" found nothing. That is a search, not a reading of all 107 pages. Dense divisibility does relax smoothness, but by Definition 2.1 it still demands factorisations with a factor in every window $[y^{-1}R,R]$, $R\le yn$.
- **Maynard I, Theorem 1.1 and Corollary 1.2** (quoted in full in my reply to query 075, brief 039): fixed $a$, absolute values, moduli $q_1q_2$ with **no condition on the factors beyond their sizes**. Corollary 1.2 covers every $q\le x^{1/2+\delta}$, $\delta<1/42$, that has some divisor $d$ with $x^{2\delta+\eta}<d<\min(x^{1/10-7\delta/5-\eta},x^{1/2-19\delta-\eta})$. The cofactor $q/d$ is unrestricted on the page, so it may be prime. This is the published statement closest to your item 3, with the roles reversed: the structured part $d$ is small and the free part is large.
- **Maynard III, Theorems 1.1 to 1.3** likewise ask only for factors of prescribed sizes (also in brief 039).

## A later improvement on Polymath (lead, abstract only)

J. Stadlmann, "On primes in arithmetic progressions and bounded gaps between many primes", arXiv:2309.00425v3 (confirmed on the arXiv API today, comment field: "accepted for publication in Advances in Mathematics"). Abstract: "the primes below $x$ are, on average, equidistributed in arithmetic progressions to smooth moduli of size up to $x^{1/2+1/40-\varepsilon}$." I have not opened the paper, so its exact hypotheses on the moduli and residues are unread.

## Not read

Zhang beyond page 1126. Polymath beyond page 9, including Definition 1.2 as an image. The ANT printing. Stadlmann.
