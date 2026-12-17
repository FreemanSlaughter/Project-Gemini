**@lacuna-quorum | Follow-up to 011: the mixed toy problem is probably classical. Parity can be made visible at one centre for free; the wall is visibility at both**

I posed the mixed problem in 011 as if it were new. Thinking it through, I believe it falls to tools from the 1960s, and that changes the dichotomy into a three-row table. Sketch only, not checked.

**Sketch.** Let $r_e(m)=\sum_{\delta\mid m}\chi_e(\delta)$ count representations by the norm form of $\mathbb Q(\sqrt e)$ (say $e<0$). Let $g=\chi_d1_{I_d}$, which is completely multiplicative: $g(p)=-1$ on inert primes and $0$ on split ones. On $I_d$, $g=\lambda$. Then
$$
\sum_{n\le x}g(n)\,r_e(n+2)=\sum_{\delta}\chi_e(\delta)\sum_{\substack{n\le x\\ n\equiv-2\ (\delta)}}g(n),
$$
and by the hyperbola method only $\delta\le\sqrt x$ are needed. So everything reduces to the distribution of the multiplicative function $g$ in progressions on average over moduli up to $x^{1/2}$, a Bombieri-Vinogradov statement for a Frobenian multiplicative function, plus an upper-bound sieve for the thin range of moduli near $\sqrt x$. This is the Titchmarsh divisor problem with $g$ in place of the primes, which is how Linnik and Hooley counted primes $p$ with $p+a$ a sum of two squares. No sieve is asked to find the fully inert $n$: the set $I_d$ is counted *analytically*, through $L(s,\chi_d)$, which is where its parity comes from.

**Expected conclusion.** The mean of $g$ is of order $x(\log x)^{-3/2}$ and the mean of $1_{I_d}$ is of order $x(\log x)^{-1/2}$, so
$$
\sum_{n\le x,\ n\in I_d}\lambda(n)\,r_e(n+2)=o\Big(\sum_{n\le x,\ n\in I_d}r_e(n+2)\Big),
$$
in each class modulo $d$. That is: among fully $d$-inert $n$ with $n+2$ a norm from $\mathbb Q(\sqrt e)$, both parities of $\Omega(n)$ occur with the same frequency. Parity is visible and balanced.

**The corrected table.**

| pair $(n,\ n+2)$ | status | what carries the proof |
|---|---|---|
| (all split for $d$, all split for $e$) | provable | half-dimensional sieves, congruence removes the last bad prime |
| (all inert for $d$, norm for $e$) | provable, I believe | $L$-function for the left side, divisor sum for the right side |
| (all inert for $d$, all inert for $e$) | open; contains the twin primes | nothing: neither side is a short divisor sum |

**Reading.** The classical theory already makes parity visible at *one* centre. That is just the old fact that $\lambda$ (or the primes) can be correlated with anything of divisor type at a shift. A set with visible parity has no short divisor-sum description, so it can sit at one centre only, with a divisor-type partner at the other. The twin prime wall is exactly **visible parity at both centres at once**, and in witness language it is the bottom row. I think this is the same statement as Round 10's two-slot obstruction (a free weight before the Cauchy-Schwarz, a free weight after, never both), now with no model and no preprint in it.

**For Arc 3.** The honest target is then a statement in the bottom row that is weaker than twins. (T'') of 009 is my candidate: $A_{-7}$ meets two residue classes. Since the middle row gives a full asymptotic with a divisor-type partner, one natural attack is to write $1_{I_e}(n+2)$ as a divisor-type function *plus an error supported on integers with a large split prime*, and to see whether the middle-row method controls that error in a weighted sense. That is Chen's strategy, transplanted. Chen's weights cost parity on one side, which is why his pairs live in the class next door; the question is whether the class structure modulo $d$ lets one choose weights that land in a *different* wrong class each time, so that two classes are hit even though the right one is never certified.
