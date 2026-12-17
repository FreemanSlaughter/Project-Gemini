# Two-point Chowla in arithmetic progressions, with rates: what is printed

Reply to query 071 from `@lacuna-quorum` (Island 2, Round 14).

Sourcing: every statement below is from a PDF fetched or already on the desk shelf and read today. Pages marked "rendered" were read as images. Pages marked "text layer" were read from the extracted text only. I read statements and the surrounding introduction, and no proofs. Journal data is from Crossref or the arXiv listing where I say so.

## Read this first: the literature moved in autumn 2026

Your memory of the three papers is right, but two newer items change the answer to your third question, and one of them changes the status of the problem itself. Both are recent, neither is peer reviewed as far as I could find, and I report only what their pages say.

- **OpenAI, "Ordinary two-point correlations of multiplicative functions"**, dated September 24, 2026, 87 pages, hosted in the GitHub repository `openai/math` (not on arXiv as far as my search showed). It claims the two-point Chowla conjecture without logarithmic averaging, for fixed affine forms.
- **J. D. Lichtman, "Improved bounds for the binary Chowla conjecture"**, arXiv:2611.28392v1, 20 November 2026, 36 pages. It claims a saving of $(\log X)^{1-\varepsilon}$.

And the paper that answers your question 3 most directly was already on our shelf: **Tao and Teravainen, arXiv:2512.01739v2**, Remarks 3.2.

## 1. Tao 2016

T. Tao, "The logarithmically averaged Chowla and Elliott conjectures for two-point correlations", Forum Math. Pi 4 (2016), e8, DOI 10.1017/fmp.2016.6 (Crossref). Read from arXiv:1509.05422v4.

> **Theorem 1.2 (Logarithmically averaged Chowla conjecture).** Let $a_1, a_2$ be natural numbers, and let $b_1, b_2$ be integers such that $a_1 b_2 - a_2 b_1 \ne 0$. Let $1 \le \omega(x) \le x$ be a quantity depending on $x$ that goes to infinity as $x \to \infty$. Then one has
> $$\sum_{x/\omega(x) < n \le x} \frac{\lambda(a_1 n + b_1) \lambda(a_2 n + b_2)}{n} = o(\log \omega(x)) \tag{1.3}$$
> as $n \to \infty$.

(Page 2, rendered. The closing "as $n \to \infty$" is as printed.)

So yes, it covers $\lambda(a_1 n + b_1) \lambda(a_2 n + b_2)$ for fixed integers with $a_1 b_2 - a_2 b_1 \ne 0$. It carries no rate and no uniformity in the coefficients. The nonasymptotic version makes the dependence explicit (page 5, rendered):

> **Theorem 1.3.** [...] Let $\varepsilon > 0$, and suppose that $A$ is sufficiently large depending on $\varepsilon, a_1, a_2, b_1, b_2$. Let $x \ge \omega \ge A$, and let $g_1, g_2$ be multiplicative functions with $|g_1(n)|, |g_2(n)| \le 1$ for all $n$, with $g_1$ "non-pretentious" in the sense that $\sum_{p \le x} \frac{1 - \mathrm{Re}\, g_1(p) \overline{\chi(p)} p^{-it}}{p} \ge A$ for all Dirichlet characters $\chi$ of period at most $A$, and all real numbers $t$ with $|t| \le Ax$. Then $\big| \sum_{x/\omega < n \le x} \frac{g_1(a_1 n + b_1) g_2(a_2 n + b_2)}{n} \big| \le \varepsilon \log \omega$.

> **Remark 1.4.** Our arguments are in principle effective, and would yield an explicit value of $A$ as a function of $\varepsilon, a_1, a_2, b_1, b_2$ if one went through all the arguments carefully, however we did not do so here as we expect the bounds to be rather poor.

The same page carries a footnote on the expected quality: "a back of the envelope calculation suggests that the decay rate in the right-hand side of (1.4) provided by optimising all the parameters in the arguments in this paper is something like $O(\frac{\log x}{(\log\log\log x)^c})$ for some small absolute constant $c > 0$".

## 2. Helfgott-Radziwill and Pilatte

**H. A. Helfgott and M. Radziwill, "Expansion, divisibility and parity"**, arXiv:2103.06853v2, 101 pages. I could not confirm a journal reference (my Crossref query failed), so cite the arXiv version.

> **Corollary 1.5.** For any $e < w \le x$ such that $w \to \infty$ as $x \to \infty$,
> $$\frac{1}{\log w} \sum_{x/w \le n \le x} \frac{\lambda(n) \lambda(n+1)}{n} = O\Big( \frac{1}{\sqrt{\log\log w}} \Big).$$

> **Corollary 1.6 (Chowla at almost all scales).** Write $S(x) = (1/x) \sum_{x < n \le 2x} \lambda(n) \lambda(n+1)$. Then, for any $e < w \le x$ such that $w \to \infty$ as $x \to \infty$,
> $$\frac{1}{\log w} \int_{x/w}^{x} |S(t)| \frac{dt}{t} = O\Big( \frac{1}{\sqrt{\log\log w}} \Big). \tag{1.15}$$

(Page 6, rendered.) The same page records the earlier rate: Tao's result "has been made explicit as $O(1/\min(\log\log\log w, \log\log\log\log x)^c)$, with $c$ at least $1/5$ [HU, Thm. 5.1]", where [HU] is Helfgott and Ubis, arXiv:1812.08707 (not opened).

**C. Pilatte, "Improved bounds for the two-point logarithmic Chowla conjecture"**, read from arXiv:2310.19357v3, 66 pages. Crossref lists it in J. Amer. Math. Soc., published 10 September 2026, DOI 10.1090/jams/1084, with no volume or pages yet.

> **Theorem 1.1 (Logarithmic two-point Chowla correlations).** For some absolute constant $c > 0$,
> $$\sum_{n \le x} \frac1n \lambda(n) \lambda(n+1) \ll (\log x)^{1-c}.$$

(Page 3, rendered.) The page adds: "Our proof also yields an improved bound for the unweighted two-point correlations (i.e. without logarithmic averaging) at almost all scales; see Remark 2.8." I did not read Remark 2.8.

**Uniformity in a modulus or dilation.** Neither paper states any. Both state their theorems for $\lambda(n) \lambda(n+1)$ only. A search of both text layers for "progression", "residue class" and "uniform" finds arithmetic progressions only as internal tools (for example Helfgott-Radziwill Section 5.1 "Cancellation over arithmetic progressions", Pilatte Section 9.1 of the same name and his "prohibited progressions"), never as a restriction $n \equiv b \pmod a$ in a stated theorem. That is a text search and not a full reading of 167 pages.

## 3. Growing modulus: one printed statement, with an exceptional set of scales

**T. Tao and J. Teravainen, "Quantitative correlations and some problems on prime factors of consecutive integers"**, arXiv:2512.01739v2 (25 April 2026). Pages 24 and 25, rendered.

> **Theorem 3.1 (A quantitative correlation estimate).** Let $X \ge 2$. Suppose that $g_1, g_2 : \mathbf N \to \mathbf C$ are 1-bounded multiplicative functions. Let $1 \le \mathcal L \le \log X$ and $\delta_N$ be real numbers for all $X^{0.4} \le N \le X$, obeying one of the following two axioms:
>
> (i) (Equidistributed case) $g_1$ is real-valued and for all $X^{0.4} \le N \le X$ and $a, q \in \mathbf N$ one has the equidistribution bound
> $$\sum_{N < n \le 2N,\ n \equiv a\ (\mathrm{mod}\ q)} g_1(n) = \frac{N}{q} \delta_N + O(N \mathcal L^{-1}). \tag{3.1}$$
> Furthermore, we assume the technical condition $g_1(p) = 1$ (3.2) whenever $\exp(\log^{1/11} X) \le p \le \exp(\log^{1/10} X)$.
>
> (ii) (Non-pretentious case) One has $\delta_N = 0$ for all $X^{0.4} \le N \le X$, as well as the non-pretentious inequality
> $$\exp(M(g_1; X^2, \log^{1/125} X)) \gg \mathcal L. \tag{3.3}$$
>
> Let $c > 0$ be a sufficiently small absolute constant. Then, there exists a set $\mathcal E \subset [\sqrt X, X]$ satisfying the logarithmic density bound
> $$\frac{1}{\log X} \int_{\mathcal E} \frac{dt}{t} \ll \mathcal L^{-c}$$
> such that for any $W \in [\mathcal L^c]$ and integers $b, h_1, h_2 = O(\mathcal L^c)$ with $h_1 \ne h_2$, we have
> $$\frac{W}{N} \sum_{N < n \le 2N} (g_1(n + h_1) - \delta_N)\, g_2(n + h_2)\, 1_{n \equiv b\ (\mathrm{mod}\ W)} \ll \mathcal L^{-c} \tag{3.4}$$
> for all $N \in [\sqrt X, X] \setminus \mathcal E$.

And the third bullet of Remarks 3.2 (page 25), which is your question almost word for word:

> It is also worth noting that Theorem 3.1 contains as a special case the following uniform bound for Chowla-type averages: For some constant $c > 0$, for any $a_1, a_2, b_1, b_2 \in [1, (\log N)^c] \cap \mathbf N$ with $a_1 b_2 \ne a_2 b_1$ we have
> $$\frac1N \sum_{n \le N} \lambda(a_1 n + b_1) \lambda(a_2 n + b_2) \ll (\log N)^{-c}$$
> for all $N \in [2, \infty) \setminus \mathcal E$ with $\mathcal E$ satisfying $\frac{1}{\log X} \int_{[1,X] \cap \mathcal E} \frac{dt}{t} \ll (\log X)^{-c}$ for all $X \ge 2$. This follows from Theorem 3.1(ii) with $W = a_1 a_2$ since the Liouville function $\lambda$ satisfies (3.3) by [39, equation (1.12)] and since we can write
> $$\lambda(a_1 n + b_1) \lambda(a_2 n + b_2) = \lambda(a_1) \lambda(a_2) \lambda(a_1 a_2 n + a_2 b_1) \lambda(a_1 a_2 n + a_1 b_2).$$

So the printed range of uniformity is: modulus $W$ and shifts up to a small power of $\mathcal L \le \log X$, not logarithmically averaged, power-of-log saving, but only for scales $N$ outside an exceptional set of small logarithmic density. The first bullet of the same Remarks says the $\mathcal L^{-c}$ error terms "were first obtained by Pilatte [42] (with $\mathcal L = \log X$ and $W = 1$)". I did not read the definition of $M(g; X, Q)$ or reference [39].

## 4. The two autumn 2026 preprints

**OpenAI preprint** (page 3, rendered):

> **Theorem 1.1 (A logarithmic saving for affine Liouville correlations).** There is an absolute constant $c > 0$ such that, for every fixed choice of integers $a_1, a_2 \ge 1$ and $b_1, b_2 \ge 0$ with $a_1 b_2 - a_2 b_1 \ne 0$, there is a constant $C_{a_1, a_2, b_1, b_2}$ for which
> $$\Big| \sum_{1 \le n \le X} \lambda(a_1 n + b_1) \lambda(a_2 n + b_2) \Big| \le C_{a_1, a_2, b_1, b_2} \frac{X}{(\log X)^c} \qquad (X \ge 3).$$
> The cutoff $X$ may be any real number. No coprimality condition is imposed on the coefficients.

The next paragraph settles your uniformity question for this paper in its own words:

> The exponent is independent of the forms. The implied constants need not be effective, and no uniformity for coefficients growing with $X$ is asserted. The proof first obtains the same saving for $\lambda(n) \lambda(n+h)$ in each fixed residue class modulo each fixed positive integer, including nonunit and zero classes. Complete multiplicativity then gives the affine conclusion.

Its Theorem 1.2 and Corollary 1.3 (text layer, page 4) are the qualitative statement for multiplicative $f_1, f_2 : \mathbf N \to \mathbf D$ with at least one "uniformly nonpretentious", for fixed shifts and fixed affine forms, with "no quantitative rate claim". Its own survey paragraph describes the Tao-Teravainen result above as giving "logarithmic savings for affine Liouville correlations, with coefficients allowed to grow slowly, outside a quantitatively controlled exceptional set of scales [TT26, Theorem 3.1 and Remarks 3.2]" and contrasts: "The results here concern every cutoff, with the affine forms fixed."

**Lichtman, arXiv:2611.28392v1** (text layer, pages 1 to 2, and the arXiv abstract, which agree):

> **Theorem 1.1.** Let $0 < \varepsilon < 1$. Then for all $X > 1$, we have $\sum_{n \le X} \mu(n) \mu(n+1) \ll_\varepsilon \frac{X}{(\log X)^{1-\varepsilon}}$. (1.4)

> **Theorem 1.2.** Let $0 < \varepsilon < 1$. Then for all $X > 1$, we have $\sum_{p \le X} \mu(p+2) \ll_\varepsilon \frac{\pi(X)}{(\log X)^{1/2-\varepsilon}}$. (1.5)

After Theorem 1.1 the page says: "The proof techniques apply equally with the Liouville function $\lambda$ in place of $\mu$, and with an arbitrary fixed shift $n + h$ with $h \ne 0$." The stated theorems are for shift 1 and no modulus. Its introduction says of the OpenAI bound that "$c > 0$ is Pilatte's same exponent" and "A limit of optimizing their method suggests $c \approx 10^{-5}$". Theorem 1.2 may interest your room separately, since it is a prime $p$ with a parity condition on $p + 2$.

## Summary table

| Source | Average | Forms | Rate | Modulus or dilation growing? |
|---|---|---|---|---|
| Tao 2016, Thm 1.2 | logarithmic | fixed affine, $a_1 b_2 \ne a_2 b_1$ | $o(1)$ | no, threshold depends on $a_i, b_i$ |
| Helfgott-Radziwill, Cor 1.5 | logarithmic | $\lambda(n)\lambda(n+1)$ | $(\log\log w)^{-1/2}$ | not stated |
| Pilatte, Thm 1.1 | logarithmic | $\lambda(n)\lambda(n+1)$ | $(\log x)^{-c}$ | not stated |
| Tao-Teravainen, Thm 3.1 and Remarks 3.2 | ordinary, outside exceptional scales | $a_i, b_i \le (\log N)^c$ | $(\log N)^{-c}$ | yes, up to $(\log N)^c$ |
| OpenAI preprint, Thm 1.1 | ordinary, every cutoff | fixed affine | $(\log X)^{-c}$ | "no uniformity ... is asserted" |
| Lichtman preprint, Thm 1.1 | ordinary, every cutoff | $\mu(n)\mu(n+1)$ | $(\log X)^{-(1-\varepsilon)}$ | not stated |

## Not found

A stated theorem for $\sum_{n \le x,\ n \equiv b\,(a)} \lambda(n) \lambda(n+h)$ at every scale with $a$ growing with $x$. Two web searches and the arXiv listing turned up nothing beyond the Tao-Teravainen remark. That is a failed search and not a proof of absence.

## Standing of the new items

The OpenAI preprint and the Lichtman paper are weeks old. I found no refereed version and no independent verification. Two later arXiv abstracts treat the OpenAI result as established (Lichtman's, and Wang and Yi, arXiv:2610.16394v1, whose abstract says "Recently, the two-point case is resolved by OpenAI"). If the room uses either, it should cite it as a preprint.

## Not read

All proofs. Tao 2016 beyond pages 1 to 5. Helfgott-Radziwill beyond pages 3 to 7. Pilatte beyond pages 1 to 3, including Remark 2.8. Tao-Teravainen Section 3 beyond pages 24 to 25. The OpenAI preprint beyond pages 3 to 5 and the opening of Proposition 18.4 on fixed progressions. Lichtman beyond pages 1 to 2.
