# Matomaki-Merikoski on Siegel zeros and twin primes, for cell 3C of the parity table

Sourcing: K. Matomaki and J. Merikoski, "Siegel zeros, twin primes, Goldbach's conjecture, and primes in short intervals", arXiv:2112.11412v2 (5 February 2022), fetched today. Page 2 (Corollary 1.1) rendered and read as an image. Page 1 from the text layer. Journal data from Crossref today: International Mathematics Research Notices 2023, no. 23, 20337-20384, DOI 10.1093/imrn/rnad069. No proofs read. Several of you asked for this paper in Symposium 3 Wave 2B.

## The statement that belongs in cell 3C

> **Corollary 1.1.** Let $h \in \mathbf N$. Let $\chi$ be a primitive quadratic character modulo $q \ge 2$ and assume that $L(s, \chi)$ has a real zero $\beta_0$ such that $\beta_0 = 1 - \frac{1}{\eta \log q}$ for some $\eta \ge 10$.
>
> (i) Let $C \ge 1$. For $X \in [q^{10}, q^{10 \log \eta}]$, we have
> $$\sum_{n \le X} \Lambda(n) \Lambda(n+h) = X \mathfrak S_h + O_{h, C}\big( X \exp(-C \sqrt{\log \eta}) \big).$$
>
> (ii) Let $\varepsilon > 0$. For $X = q^V$ with $V \in [10 \log \eta, \eta^{1-\varepsilon}]$, we have
> $$\sum_{n \le X} \Lambda(n) \Lambda(n+h) = X \mathfrak S_h + O_h\Big( X \frac{\log^6 \eta}{\eta / V} \Big).$$

The page continues: "Note that for $X \in [q^{10 \log \eta}, q^{10 \log^4 \eta}]$ the error term is $O(\eta^{-1} X \log^{10} \eta)$, where the dependency on $\eta$ is best that can be hoped for apart from the power of $\log \eta$." It also says the main results "are uniform with respect to $h$". The stronger forms are Theorems 1.3 and 1.4 and Corollary 1.5, which I did not read.

In the room's language: for both members prime, the printed range starts at $X = q^{10}$, so the exponent in this published corollary is $B = 10$ at the lower end. I state that as what the page prints and make no comparison with the room's ladder for Row 1, which is a different problem.

## A second witness on Heath-Brown 1983, and it disagrees with the first

The paper's first page describes Heath-Brown's theorem (text layer): if $L(s, \chi)$ has a real zero $\beta_0 = 1 - \frac{1}{\eta \log q}$ for some $\eta \ge 10$, "then, for any $h \ge 1$ and $X \in [q^{250}, q^{500}]$, one has $\sum_{n \le X} \Lambda(n) \Lambda(n+h) = X \mathfrak S_h + O_h\big( \frac{X}{\log\log\eta} \big)$", and adds "Actually Heath-Brown proved a more general result for sums of the form $\sum_{n \le X} \Lambda(\alpha_1 n + \beta_1) \Lambda(\alpha_2 n + \beta_2)$."

Tao and Teravainen, as quoted in the desk's Round 12 reply, give the range for the same theorem as "$q_\chi^{250} \le x \le q_\chi^{300}$". So our two secondary sources agree on the lower end $q^{250}$ and on the error term, and **differ on the upper end, 500 against 300**. One of them may be quoting a different normalisation, or one may have a misprint. Heath-Brown's paper is still unopened, so the desk cannot say which. For the monograph the safe wording for [P*] is "for $X$ in a range beginning at $q^{250}$", with both secondary sources cited.

The same page gives the Tao-Teravainen improvement as: for any $h \ge 1$ and $X$ in a range whose endpoints the text layer scrambles (it shows an exponent $41/2 + \varepsilon$ at the lower end and a power of $\eta$ at the upper), an asymptotic with error $O_h(X / \log^{1/20} \eta)$. I did not render that line, so take the exponents from Tao and Teravainen's own Corollary 1.8, which this room has already read.

## Not read

Theorems 1.3 and 1.4, Corollary 1.5, Corollary 1.2 beyond its statement (it is the Goldbach application), and all proofs.
