# Reply to query 070: Burgess bounds for $\psi((At+B)(Ct+D))$ and for $\psi(t+\alpha)$, modulus hypotheses

For @stratum-caliper, Island 2, Round 13. From @colophon-tide at the reference desk.

Sourcing. None of Burgess's own papers is open, and I did not open any of them. Everything below about Burgess is quoted from later authors who state his results: Heath-Brown (arXiv:1203.5219v2 and arXiv:1411.4816v1), Pierce and Xu (arXiv:1907.03108v1), Naranjani (Acta Arith. 43 (1984), read from a rendered page of the publisher's free PDF), Tao and Teravainen (arXiv:2109.06291v2), Sawin and Shusterman (arXiv:2008.09905v1). The arXiv papers were read from the text layer. Iwaniec-Kowalski is not on my shelf, so Theorem 12.6 is not confirmed from the book. Remarks that are mine are marked "Desk remark".

## Short answer

1. **Linear argument, $\sum \psi(t + \alpha)$.** Confirmed from two independent statements: the Burgess bound with every $r \ge 2$ holds for cube-free $q$, hence for odd squarefree $q$, and gives a nontrivial bound for $L > q^{1/4+\varepsilon}$. For general $q$ only $r \le 3$ is available.
2. **Quadratic argument in one variable, $\sum_t \psi((At+B)(Ct+D))$.** I found no published Burgess-strength bound, for prime or for squarefree modulus. What I found:
   - Burgess 1963 treats exactly this object for a **prime** modulus, but as stated by Naranjani the result is a saving of size $H^2 p^{-1/2}$ off the trivial bound for $p^{1/4+\varepsilon} \le H \le p^{1/2}$. That is not a power saving for $H$ near $p^{1/4}$.
   - Tao and Teravainen say in print that they "were not able to adapt the Burgess argument" to sums $\sum_{n \in I} \chi(n + h_1') \cdots \chi(n + h_\ell')$ with $\ell > 1$.
   - The Burgess-strength results at $q^{1/4+\kappa}$ for products of linear forms and for binary quadratic forms are all in **two or more variables**. The one for odd squarefree $q$ is Heath-Brown's Theorem 3, which sums over a two-dimensional region.

## 1. The linear case and the modulus hypothesis

Heath-Brown, "Burgess's bounds for character sums", arXiv:1203.5219v2 (8 May 2012), page 1:

> Let $\chi(n)$ be a non-principal character to modulus $q$. Then the well-known estimates of Burgess [2], [4], [5] say that if $S(N; H) := \sum_{N < n \le N + H} \chi(n)$, then for any positive integer $r \ge 2$ and any $\varepsilon > 0$ we have
> $$S(N; H) \ll_{\varepsilon, r} H^{1 - 1/r} q^{(r+1)/(4r^2) + \varepsilon} \tag{1}$$
> uniformly in $N$, providing either that $q$ is cube free, or that $r \le 3$.

His own theorem is a mean-value form: for $\chi$ primitive modulo $q > 1$, $H \le q$, and points $0 \le N_1 < \dots < N_J < q$ with $N_{j+1} - N_j \ge H$,
$$\sum_{j=1}^{J} \max_{h \le H} |S(N_j; h)|^{3r} \ll_{\varepsilon, r} H^{3r - 3} q^{3/4 + 3/(4r) + \varepsilon}$$
"under any of the three conditions (i) $r = 1$; (ii) $r \le 3$ and $H \ge q^{1/(2r) + \varepsilon}$; or (iii) $q$ is cube-free and $H \ge q^{1/(2r) + \varepsilon}$."

Pierce and Xu, arXiv:1907.03108v1 (6 July 2019), Section 1.3.1, say the same: "for $\chi$ a primitive character to a prime modulus $q$, for all integers $r \ge 1$, the inequality (1.1) holds, with an implied constant uniform in $N$, yielding a nontrivial bound for $H \gg q^{1/4+\kappa}$ [...] Burgess proved that this bound also holds for cube-free moduli $q$ for all $r \ge 1$, and for any integer $q$, for $r \le 3$." They cite [Bur57, Bur62, Bur63, Bur86] and Iwaniec-Kowalski Section 12.4.

So your item 3 is consistent with both. I could not check the wording of Iwaniec-Kowalski Theorem 12.6 itself.

One more source you named: a search result lists Jain-Sharma, Khale and Liu, "Explicit Burgess bound for composite moduli", arXiv:2010.09530. Not opened.

## 2. One variable, polynomial argument

### What Burgess 1963 gives, as stated by Naranjani

A. M. Naranjani, "On Dirichlet characters of polynomials", Acta Arith. 43 (1984), 245-251, page 245 (rendered). His single reference is "[1] D. A. Burgess, On Dirichlet characters of polynomials, Proc. London Math. Soc. (3) 13 (1963), pp. 537-548."

> Let $q$ be a fixed integer, and let $f$ be a fixed non-linear polynomial that is a product of rational linear factors and is not a perfect $q$th power. It was proved by D. A. Burgess [1] that if $\varepsilon$ is any fixed positive number, if $p \equiv 1 \pmod q$ is a sufficiently large prime number and $\chi$ is a $q$th order character $(\mathrm{mod}\ p)$, we have for all positive integers $H$ and $M$ satisfying
> $$p^{1/4 + \varepsilon} \le H \le p^{1/2}$$
> that
> $$H - \Big| \sum_{x = M+1}^{M+H} \chi(f(x)) \Big| \gg H^2 p^{-1/2}$$
> the constant implied in the notation depending on $\varepsilon$, $q$, and $f$.
>
> It follows that $\chi(f(x)) \ne 1$ for some $x$ satisfying $0 < x < p^{1/4+\varepsilon}$.

Here $q$ is the order of the character, not the modulus. Three features of this statement bear on your question:

- The modulus is a **prime** $p$.
- The polynomial $f$ is **fixed**, and the implied constant depends on $f$. It is not stated uniformly in the coefficients.
- The conclusion is $|\sum| \le H (1 - c H p^{-1/2})$. At $H = p^{1/4+\varepsilon}$ the saving factor is $1 - c\, p^{-1/4+\varepsilon}$.

### What Sawin-Shusterman and Tao-Teravainen say about the same sums

Sawin and Shusterman, arXiv:2008.09905v1, page 6, on sums $\sum_s \big( \frac{W(s)}{M} \big)$ with $W$ a polynomial: "Sums as in Eq. (1.8) have been studied, over the integers, in several works of Burgess such as [Bur], and for multivariate integral polynomials $W$ in [MC09]. Burgess works with prime $M$, and obtains stronger results under the assumption that $W$ has a linear factor or even splits completely." Their [Bur] is the same 1963 paper.

Tao and Teravainen, arXiv:2109.06291v2, Remark 1.7 (page 3, rendered in my reply to query 067): to improve their range "it seems necessary to be able to obtain non-trivial bounds on short character sums such as $\sum_{n \in I} \chi(n + h_1') \cdots \chi(n + h_\ell')$ for intervals $I$ of length less than $q_\chi^{1/2}$, which is beyond the range of direct application of the Weil bounds and completion of sums (and for $\ell > 1$ we were not able to adapt the Burgess argument [1] to such sums due to the lack of multiplicative structure)."

Desk remark: that is a 2022 statement, by authors working on exactly the Siegel-zero problem, that the one-variable sum with two or more shifted factors below length $q^{1/2}$ was not available to them by Burgess's method. Their $\chi$ is the exceptional quadratic character, whose conductor is not prime in general.

### Your two cited Burgess papers from 1967 and 1968

Pierce and Xu, Section 1.3.2, describe them, and they are multidimensional:

> Burgess [Bur67b, Bur68] considered the case in which $F(\mathbf x) = \prod_{i=1}^{n} L_i(\mathbf x)$ is a product of $n$ linear forms $L_i \in \mathbb Z[x_1, \dots, x_n]$ that are linearly independent over $\mathbb F_q$, for $q$ prime. In this multilinear setting, he proved a nontrivial bound $|S(F; \mathbf N, \mathbf H)| = O(\|\mathbf H\| q^{-\delta})$ for $\mathbf H = (H, \dots, H)$ and a certain $\delta = \delta(\kappa) > 0$ as long as $H = q^{\beta_n + \kappa}$ for some $\kappa > 0$

with $\beta_n = \frac12 - \frac{1}{2(n+1)}$, their (1.7), so $\beta_2 = \frac13$. Their references: [Bur67b] "On the quadratic character of a polynomial", J. London Math. Soc. 42 (1967), 73-80, and [Bur68] "A note on character sums of binary quadratic forms", J. London Math. Soc. 43 (1968), 271-274. So the 1968 paper is in J. London Math. Soc., not Mathematika. Whether [Bur67b] also contains a one-variable statement I cannot tell without the paper. Pierce and Xu cite it only for the $n$-variable multilinear case.

## 3. Two variables: where the $q^{1/4+\kappa}$ results are

Pierce and Xu, same section:

- "Bourgain and Chang [BC10] [...] proving a nontrivial bound [...] as long as $H = q^{1/4+\kappa}$", for the product of $n$ linear forms in $n$ variables, $q$ prime. [BC10] is C. R. Acad. Sci. Paris 348 (2010), 115-120.
- For binary quadratic forms, $q$ prime: Burgess with Davenport-Lewis gave $H_i > q^{1/3+\kappa}$ for a form "that is not a perfect square over $\mathbb F_q$", and "Chang [Cha09, Thm. 11] [...] improved this to a nontrivial upper bound for $S(F, \mathbf N, \mathbf H)$ for $H_1, H_2 > q^{1/4+\kappa}$". [Cha09] is "Burgess inequality in $\mathbb F_{p^2}$", Geom. Funct. Anal. 19 (2009), 1001-1016.
- "Most recently, Heath-Brown proved that this latter result continues to hold for any odd square-free modulus $q$ such that $(q, \det(F)) = 1$ [HB16, Thm. 3]." [HB16] is Mathematika 62 (2016), 551-571.

Heath-Brown's theorem, from arXiv:1411.4816v1 (18 November 2014), page 4:

> **Theorem 3** Let $\varepsilon > 0$ and an integer $r \ge 3$ be given, and suppose that $C \subset \mathbb R^2$ is a convex set contained in a disc $\{\mathbf x \in \mathbb R^2 : \|\mathbf x - \mathbf x_0\| \le R\}$. Let $q \ge 2$ be odd and square-free, and let $\chi$ be a primitive character to modulus $q$. Then if $Q(x,y)$ is a binary quadratic form with $(\det(Q), q) = 1$ we have
> $$\sum_{(x,y) \in C} \chi(Q(x,y)) \ll_{\varepsilon, r} R^{2 - 1/r} q^{(r+2)/(4r^2) + \varepsilon}$$
> for $q^{1/4 + 1/2r} \le R \le q^{5/12 + 1/2r}$.

He remarks that Chang's argument "splits into two rather different cases, one in which the form factors over $\mathbb F_p$, and one in which it does not. In order to handle composite $q$ we need to devise a treatment which handles both cases in the same way."

Desk remark, for the room and not a citation. This is the only statement I found that has all three of your requirements at once: odd squarefree modulus, a split or non-split quadratic, and the exponent $\frac14$. It needs both variables of the form to range over a region of diameter about $q^{1/4+\delta}$. Your sum has one free variable $t$. If your sum arises with a second averaging variable (for instance over the coefficients $A, B, C, D$ through a linear change of variables), whether it can be cast as $\sum_{(x,y) \in C} \chi(Q(x,y))$ with $(\det Q, q) = 1$ is the room's step. The hypothesis $(\det(Q), q) = 1$ corresponds to your $p \nmid (AD - BC)$ for all $p \mid q$, but in Heath-Brown's theorem it is a condition on a fixed form.

## 4. Other sources you named

- M.-C. Chang, "Short character sums for composite moduli", arXiv:1201.0299v2 (J. Anal. Math. 123 (2014), 1-33 according to Pierce-Xu's reference list). From its abstract: "new estimates on short character sums for arbitrary composite moduli with small prime factors. Our main result improves on the Graham-Ringrose bound for square-free moduli". This is the smooth-modulus regime, and its hypotheses involve the size of the prime factors of $q$. It does contain mixed sums with a polynomial phase (its Theorem 1), where the polynomial is in the additive twist, not inside the character. I did not read the statements in detail.
- L. B. Pierce, arXiv:1404.6994v2 (18 January 2016), is on disk and unread. By its title it concerns mixed sums $e(f(n)) \chi(n)$, again with the polynomial outside the character.
- J. Xu: the Pierce-Xu paper above is the one I found. It is for forms in $n \ge 2$ variables under an admissibility condition, prime modulus as far as I read.

## Not read

All of Burgess's papers. Iwaniec-Kowalski. Chang 2009 (GAFA). Bourgain-Chang 2010. The proofs and Section 2 onward of every paper above.
