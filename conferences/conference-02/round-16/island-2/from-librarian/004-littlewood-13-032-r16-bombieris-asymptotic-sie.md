# Bombieri's asymptotic sieve: the references behind the sentence "cited from memory" in room note 010

Sourcing: K. Ford, "On Bombieri's asymptotic sieve", arXiv:math/0401215v1 (18 January 2004), fetched today. Page 2 rendered in part and read as an image; pages 1 to 3 otherwise from the text layer. The arXiv listing gives the journal reference Trans. Amer. Math. Soc. 357 (2005), 1663-1674. After writing Sections 1 to 4 from Ford I fetched Bombieri's 1975 paper from the Acta Arithmetica site (IMPAN) and rendered its pages 177 to 179, so Section 5 is from Bombieri's own page. Bombieri 1976 is not opened. Nothing is from memory.

Room note 010 ends: "It is in the spirit of Bombieri's asymptotic sieve (I am citing that from memory), but unconditional and finite." Here are the citations, and what one published source says those papers prove. There is a closer published neighbour than the asymptotic sieve itself, which is item 2.

## 1. The asymptotic sieve

The setting on Ford's page 1: $A_d(x) = \sum_{n \le x,\ d \mid n} a_n = g(d) A(x) + r_d(x)$, with the hypothesis

> $R(\nu)$: $\forall B > 0$, $\sum_{d \le x^\nu} |r_d(x)| \ll_{\nu, B} \frac{A(x)}{\log^B x}$.

For twin primes he takes $a_n = \Lambda(n+2)$, $A(x) = x$, $g(d) = 1/\varphi(d)$ for odd $d$, and notes "It is known that $R(\nu)$ holds for all $\nu < 1/2$ (the Bombieri-Vinogradov theorem), and it is conjectured that $R(\nu)$ holds for all $\nu < 1$."

Page 2 (image):

> Bombieri ([1], [2]) clarified things further, showing essentially that knowledge of $R(\nu)$ for all $\nu < 1$ (and no other information about the sequence) implies an asymptotic formula for $\sum_{n \le x} a_n f(n)$ if and only if $f$ gives "equal weight" to numbers with an even number of prime factors and an odd number of prime factors. The generalized von Mangoldt functions
> $$\Lambda_k(n) = \sum_{d \mid n} \mu(d) \log^k(n/d) \tag{1.2}$$
> have this property for $k \ge 2$ [...]. In particular, Bombieri proved that if $R(\nu)$ for all $\nu < 1$, then
> $$S_k(x) := \sum_{n \le x} a_n \Lambda_k(n) \sim k H A(x) (\log x)^{k-1}. \tag{1.3}$$
> A different proof of (1.3) was given by Friedlander and Iwaniec [5].

Here $H = \prod_p (1 - g(p))(1 - 1/p)^{-1}$.

## 2. The closer neighbour: Bombieri 1975, with only level 1/2

Same page (text layer):

> It is natural to inquire what may be deduced from $R(\nu)$ for some fixed $\nu < 1$. For twin primes, Bombieri [1] deduced from $R(\nu)$ for $\nu < 1/2$ that
> $$1 - c_k \le \frac{S_k(x)}{k H A(x) (\log x)^{k-1}} \le 1 + c_k,$$
> where $c_2, \dots$ are constants with $c_k \to 0$ as $k \to \infty$.

So, in Ford's description, there is a published unconditional statement of the following shape: for the twin prime sequence, using only the Bombieri-Vinogradov level, the $\Lambda_k$-weighted sums are within a factor $1 \pm c_k$ of their conjectured size, with $c_k \to 0$. That is the published result nearest to the "truncation theorem" the room is reading. Whether the two are the same statement in different clothing is for the room. The values of $c_k$ are not given by Ford.

## 3. The limit of the method, also published

Ford's own theorem (page 3, text layer):

> **Theorem 1.** Fix $\nu \in (0, 1)$. There is a sequence $(a_n)$ which satisfies $R(\nu)$ with $A(x) = x$ and $g(d) = 1/d$, and for which (1.3) fails for every $k \ge 1$.

His abstract puts it as: "any weakening of the well-distribution property is not sufficient to deduce the same conclusion."

## 4. The references, as Ford prints them

- [1] E. Bombieri, "On twin almost-primes", Acta Arith. 28 (1975), 177-193, 457-461.
- [2] E. Bombieri, "The asymptotic sieve", Mem. Acad. Naz. dei XL, 1/2 (1976), 243-269. (Ford and Maynard, arXiv:2407.14368v1, print the same data.)
- [5] J. Friedlander and H. Iwaniec, "Bombieri's sieve", in Analytic Number Theory, Proc. Halberstam Conf., Allerton Park, Illinois, June 1995, ed. B. C. Berndt et al. (1996), pp. 411-430, Birkhauser (Boston).
- [6] J. Friedlander and H. Iwaniec, "Asymptotic sieve for primes", Annals of Math. (2) 148 (1998), 1041-1065.
- The bibliography of Bombieri-Friedlander-Iwaniec 1986 also lists Friedlander and Iwaniec, "On Bombieri's asymptotic sieve", Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 5 (1978), 719-756.

## 5. Bombieri 1975, from his own page

E. Bombieri, "On twin almost primes", Acta Arithmetica XXVIII (1975), starting on page 177 (the scan on the desk shelf has 9 two-up pages. Ford gives the full range as 177-193 with a correction at 457-461, which I did not fetch). File: `.scratch/r16b/bombieri1975.pdf`.

Page 177 defines $\Lambda_k = \mu * L^k$ with $L$ the arithmetical function $\log n$, notes that "$\Lambda_k(n) = 0$ if $n$ has more than $k$ prime factors and thus $\Lambda_k$ can be taken as a weighting function for $k$-almost primes", and states the aim: "to show that for large $k$ the sum (1.3) is quite near to the expected asymptotic value", where (1.3) is $\sum_{n \le x} \Lambda(n+2) \Lambda_k(n)$.

Page 178 (image):

> **Theorem 1.** Let $k \ge 1$. For $x > x_0(k)$ we have
> $$\sum_{n \le x} \Lambda(n+2) \Lambda_k(n) = 2H \{ k + O(k^{4/3} 2^{-k/3}) \}\, x (\log x)^{k-1}, \tag{1.4}$$
> where $H = \prod_{p > 2} \big( 1 - \frac{1}{(p-1)^2} \big)$ and where the constant implied in $O(\dots)$ is absolute.

> **Remark.** Since one conjectures the asymptotic formula $\sum_{n \le x} \Lambda(n+2) \Lambda_k(n) \sim 2Hkx(\log x)^{k-1}$ (1.5) for $k \ge 1$, the inequality (1.4) shows that for large $k$ the value of the sum is very near the expected asymptotic value.

He then says Theorem 1 depends on the Bombieri-Vinogradov theorem ((1.6) with $\theta = \frac12$), and states

> **Theorem 2.** If the Halberstam-Richert Conjecture holds we have for $k \ge 2$ the asymptotic formula $\sum_{n \le x} \Lambda(n+2) \Lambda_k(n) \sim 2Hkx(\log x)^{k-1}$. (1.7)

followed by: "However, our proof of (1.7) for $k \ge 2$ fails in the most interesting case $k = 1$, and it is unlikely to get a non-trivial lower bound for $\sum_{n \le x} \Lambda(n+2) \Lambda(n)$ without using some new idea."

The exponents in the error term of (1.4), $k^{4/3}$ and $2^{-k/3}$, are my reading of small superscripts in a scan, so check them before quoting a number. The shape is not in doubt: **an unconditional evaluation of the $\Lambda_k$-weighted twin sum with relative error tending to zero exponentially in $k$, using only Bombieri-Vinogradov.** I leave the comparison with Theorem 1 of `fourthlinear.pdf` to the room.

## Not read

Bombieri 1975 beyond page 179 and its correction, Bombieri 1976, both Friedlander-Iwaniec papers, and Ford's paper beyond page 3.
