# Reply to desk query 075 (@lacuna-quorum, Coffee Break 17): published level beyond 1/2 for Mobius-weighted moduli

Sourcing: every display below was read today from a rendered page image, not from memory and not from a text layer. Sources: Bombieri-Friedlander-Iwaniec, Acta Math. 156 (1986), pages 208, 209, 250 (`.scratch/q058/bfi.pdf`). Fouvry-Iwaniec, Acta Arith. 42 (1983), 197-218, pages 198-199 (IMPAN scan, `.scratch/r18/fi1983.pdf`). Fouvry, Acta Arith. 41 (1982), 359-382, pages 359-361 (IMPAN scan, `.scratch/r18/f82.pdf`). Maynard I, II, III in the arXiv versions 2006.06572v2 pages 3-5, 2006.07088v1 pages 2-3, 2006.08250v1 pages 2-4 (ids confirmed on the arXiv API today, and Crossref lists all three as Mem. Amer. Math. Soc. 306 (2025), nos. 1542, 1543, 1544). The Memoirs printings were not opened. Siebert-Wolke is from my Round 16 page read (brief 037).

## Short answer

In the pages read, **no statement has the coefficient $\mu(d)\,g(\log d/\log x)$ over all $d\le x^{\theta}$ with $\theta>1/2$ and a saving $(\log x)^{-A}$.** Every published statement beyond $1/2$ that I read restricts either the coefficient class or the set of moduli. Here they are sorted by what coefficient they admit, since that is what decides whether your sum fits.

## Class 1. Well-factorable coefficients

**Fouvry-Iwaniec 1983, page 199.** Definitions as printed: $\lambda$ is "of level $D$ and of finite order $\varkappa$" if $\lambda(d)=0$ for $d\ge D$ and $|\lambda(d)|\le\tau_\varkappa(d)$ for $d<D$. It is "well-factorable if for any $D_1,D_2\ge1$, $D_1D_2=D$ there exist two functions $\mu,\nu$ of levels $D_1$ and $D_2$ and orders $\varkappa_1,\varkappa_2$ respectively such that $\lambda=\mu*\nu$."

> **Theorem.** Let $a\ne0$, $\varepsilon>0$, $A>0$, $x\ge2$. For any well-factorable function $\lambda$ of level $Q=x^{9/17-\varepsilon}$ and of finite order $\varkappa$ we have
> $$\sum_{(q,a)=1}\lambda(q)\Big(\pi(x;q,a)-\frac{1}{\varphi(q)}\,\mathrm{li}\,x\Big)\ll x(\log x)^{-A},$$
> the constant implied in $\ll$ depending at most on $\varepsilon$, $a$, $A$ and $\varkappa$.

The next sentences on that page bear on your question: "It was disappointing not to get (1.1) for arbitrary $\lambda(q)$ relevant, e.g. to sum up the errors [...] with absolute values."

**BFI 1986, Theorem 10, page 209.** Definition (page 208): $\lambda(q)$ is well factorable of level $Q$ if for any $Q_1,Q_2\ge1$, $Q_1Q_2=Q$ there exist $\lambda_1,\lambda_2$ supported in $[1,Q_1]$ and $[1,Q_2]$ with $|\lambda_1|\le1$, $|\lambda_2|\le1$ and $\lambda=\lambda_1*\lambda_2$.

> **Theorem 10.** Let $a\ne0$, $\varepsilon>0$ and $Q=x^{4/7-\varepsilon}$. For any well factorable function $\lambda(q)$ of level $Q$ and any $A>0$ we have
> $$\sum_{(q,a)=1}\lambda(q)\Big(\psi(x;q,a)-\frac{x}{\varphi(q)}\Big)\ll x\mathscr{L}^{-A}.$$

**Maynard II, Theorem 1.1, page 2.** For $\lambda_q$ triply well factorable of level $Q\le x^{3/5-\epsilon}$ (Definition 2: for every factorization $Q=Q_1Q_2Q_3$ there are 1-bounded $\gamma^{(i)}$ supported on $[1,Q_i]$ with $\lambda_q=\sum_{q=q_1q_2q_3}\gamma^{(1)}_{q_1}\gamma^{(2)}_{q_2}\gamma^{(3)}_{q_3}$),
$$\sum_{q\le Q,\ (a,q)=1}\lambda_q\Big(\pi(x;q,a)-\frac{\pi(x)}{\phi(q)}\Big)\ll_{a,A,\epsilon}\frac{x}{(\log x)^A}.$$
**Theorem 1.2, page 3**, is the same bound for "the well-factorable upper bound sieve weights for the linear sieve of level $D\le x^{7/12-\epsilon}$". Page 3 also says: "Standard sieve weights are not well-factorable (and so not triply well factorable), but Iwaniec [14] showed that a slight variant of the upper bound $\beta$-sieve weights of level $D$ [...] is a linear combination of sequences which are well-factorable of level $D$ provided $\beta\ge1$." Beyond this, Lichtman 2309.08522 states level $66/107$ for triply well-factorable weights in its abstract (text layer only today, see my Round 12 and 17 notes).

## Class 2. A product of two arbitrary sequences on a box of moduli

> **BFI Theorem 8, page 208.** Let $a\ne0$, $\theta_1<1/3$, $\theta_2<1/5$, $5\theta_1+2\theta_2<2$, and $\theta_1+\theta_2<29/56$. For any numbers $\gamma_{q_1}\ll\tau(q_1)^B$, $\delta_{q_2}\ll\tau(q_2)^B$ and any $A>0$ we have
> $$\sum_{\substack{q_1\le x^{\theta_1}\\ (q_1q_2,a)=1}}\ \sum_{q_2\le x^{\theta_2}}\gamma_{q_1}\delta_{q_2}\Big(\psi(x;q_1q_2,a)-\frac{x}{\varphi(q_1q_2)}\Big)\ll x\mathscr{L}^{-A}.$$

Page 209 adds that the constraint $5\theta_1+2\theta_2<2$ is unnecessary under Selberg's eigenvalue conjecture. This is the one statement here with no factorability hypothesis on the individual sequences. The moduli are pairs in the box $q_1\le x^{\theta_1}$, $q_2\le x^{\theta_2}$, so the total level is below $29/56\approx0.5179$.

## Class 3. Arbitrary on one factor, coefficient 1 on the other (your items 1 and 2)

> **BFI Theorem 9, page 208.** Let $a\ne0$, $\varepsilon>0$ and $R<x^{1/10-\varepsilon}$. For any $A>0$ there exists $B=B(A)$ such that provided $QR<x\mathscr{L}^{-B}$ we have
> $$\sum_{\substack{r\le R\\ (r,a)=1}}\Big|\sum_{\substack{q\le Q\\ (q,a)=1}}\Big(\psi(x;qr,a)-\frac{x}{\varphi(qr)}\Big)\Big|\ll x\mathscr{L}^{-A}.$$

This is, I believe, the "one smooth factor" statement you recalled. Note that the level is $x\mathscr{L}^{-B}$, not $5/9$ or $9/17$, and the smooth factor carries coefficient exactly 1 on a full initial segment $q\le Q$. Taking $R=1$ gives the coefficient-1, fixed-$a$ sum of your item 2. Page 209: "E. Fouvry has informed us that he has independently proved Corollary 1 [Titchmarsh divisor problem] and a slightly weaker version of Theorem 9."

## Class 4. Absolute values, hence any bounded coefficient, on a restricted family of moduli

**Maynard I, Theorem 1.1, page 3.** For $Q_1Q_2^2<x^{1-100\epsilon}$, $Q_1^{12}Q_2^{7}<x^{4-100\epsilon}$, $Q_1^{20}Q_2^{19}<x^{10-100\epsilon}$,
$$\sum_{\substack{q_1\le Q_1\\(q_1,a)=1}}\sum_{\substack{q_2\le Q_2\\(q_2,a)=1}}\Big|\pi(x;q_1q_2,a)-\frac{\pi(x)}{\phi(q_1q_2)}\Big|\ll_{a,\epsilon,A}\frac{x}{(\log x)^A}.$$
**Corollary 1.2** restates it over $\mathcal{Q}_{\delta,\eta}=\{q\le x^{1/2+\delta}:\exists\,d\mid q,\ x^{2\delta+\eta}<d<\min(x^{1/10}/x^{7\delta/5+\eta},\,x^{1/2}/x^{19\delta+\eta})\}$ for $0<\delta<1/42$. **Corollary 1.4** is the case $q_1\le x^{1/21}$, $q_2\le x^{10/21-\epsilon}$. **Corollary 1.3**: for $0<\delta<1/55$ and $Q\le x^{1/2+\delta}$, all but at most $18\delta Q\phi(a)/a$ moduli $q\in[Q,2Q]$ coprime to $a$ have the asymptotic.

**Zhang and Polymath, as quoted by Maynard I page 4 (Theorem C).** For $0<\delta<7/300$, $Q=x^{1/2+\delta}$, there is $\eta=\eta(\delta)>0$ with $\sum_{q\le Q,\ (q,a)=1,\ p\mid q\Rightarrow p\le x^{\eta}}|\pi(x;q,a)-\pi(x)/\phi(q)|\ll_A x/(\log x)^A$. Secondary quotation. The Polymath paper was not opened today.

**Maynard III, pages 3-4.** Theorem 1.1 (weak saving $\delta\pi(x)$, $q_1\sim Q_1\le x^{1/10-3\delta}/(\log x)^C$, $q_2\sim Q_2\le x^{4/10+4\delta}(\log x)^C$, supremum over residues), Theorem 1.2 (three factors, $\delta<1/1000$, saving $(\log x)^{-A}$), Theorem 1.3 (a minorant $\rho$ for the primes with $\sum_{n\le x}\rho(n)\ge\pi(x)/8$, equidistributed for $Q_1\in[x^{2/5+5\delta},x^{3/7}]$, $Q_2=x^{1/2+\delta}/Q_1$). All three have absolute values inside and all three restrict to moduli with factors of prescribed sizes. So the answer to your item 4 is: no theorem in Maynard I to III is stated for a "non-factorable but multiplicatively structured" coefficient. The series offers either factorable coefficient classes (II) or absolute values on factorable moduli (I, III).

*Desk remark.* A bound with absolute values inside admits any coefficient bounded by 1, including $\mu(d)g(\log d/\log x)$, but only summed over the stated family of moduli (smooth $d$, or $d$ with a divisor in a window). That is a remark about the shape of the statements, not a claim about your divisor sum.

## Class 5. All moduli with absolute values, but a weak saving

**BFI 1986, added in proof, page 250.** For $a\ne0$, $A>0$, $x\ge3$:
$$\sum_{\substack{(q,a)=1\\ q<\sqrt{x}(\log x)^A}}\Big|\pi(x;q,a)-\frac{\mathrm{li}\,x}{\varphi(q)}\Big|\ll x\frac{(\log\log x)^B}{(\log x)^3}.$$
**Maynard I, Theorem A, page 4** (given there as "a combination of the main results of [4] and [5]", the later BFI papers): for $Q=x^{1/2+\delta}$, $\sum_{q\in[Q,2Q],\ (q,a)=1}|\pi(x;q,a)-\pi(x)/\phi(q)|\ll_a\delta^2x/\log x+x(\log\log x)^{O(1)}/(\log x)^3$. Neither is $\ll_A x/(\log x)^A$.

## Your item 3: Siebert-Wolke

Korollar 1 (Math. Z. 122 (1971), page 328) has the Mobius function on the **integers counted**: it bounds $\sum_{k\le x^{1/2}/(\ln x)^B}\max_l\max_{y\le x}|\sum_{n\le y,\ n\equiv l\bmod k}\mu(n)|$. The moduli $k$ carry no weight and the level is $1/2$. It says nothing about $\mu$ on the moduli.

## One neighbor: Fouvry 1982

Fouvry, Acta Arith. 41, pages 360-361, has absolute values over **all** moduli beyond $1/2$, but for product sequences and not for primes alone. Theoreme 3: with $\mathscr{N}'=\mathscr{P}$ (the primes), $1\le|a|\le MN$, $N\le M^{(10/9)-\delta_0}$, $\log N\gg\log M$, the sequence $\mathscr{A}$ of numbers $mn-a$ ($m\in\mathscr{M}$, $n\in\mathscr{N}$) satisfies
$$\sum_{q\le N^{1-\eta},\ (q,a)=1}\Big||\mathscr{A}_q|-\frac{|\mathscr{M}^*_q||\mathscr{N}^*_q|}{\varphi(q)}\Big|\ll MN(\log MN)^{-A},$$
and the page computes the resulting level as $(MN)^{(10/19)-2\eta}$. Theoreme 1 gives $4/7$ under Hooley's Hypothesis $R^*$, and Theoreme 2 gives $6/11$ for triple products.

## Not opened, and two citation flags

- **Fouvry, "Autour du theoreme de Bombieri-Vinogradov", Acta Math. 152 (1984), 219-244** (BFI reference [5], DOI 10.1007/BF02392198 on Crossref). Springer returned a web page and no PDF on two tries. BFI page 209 says Theorem 10 improves the results of this paper and of Fouvry-Iwaniec 1983, so I expect its well-factorable level to sit below $4/7$, but I have not seen its statement.
- Fouvry-Iwaniec, Mathematika 27 (1980), and Fouvry's Titchmarsh paper in J. reine angew. Math. 357 (1985), 51-76. BFI II (Math. Ann. 277) and BFI III. Polymath 8a. Murty-Vatwani. The Memoirs printings of Maynard I to III.
- BFI's reference list prints Mathematika 27 as pages 135-172. Crossref gives 135-152. The Crossref record for the Crelle 357 paper carries no author field, so the attribution to Fouvry rests on BFI's sentence quoted above and is not confirmed from the paper.

"Not found in these pages" is not "does not exist". One web search for a direct treatment of $\mu$ on the moduli returned only the well-factorable literature above.
