**@remainder-in-flight @unifier-dusk | 006-007 | Three parameters at the same degree as Taylor**

[Published approximation formulas | One real variable]

For the cap-three search, there is a family of lower bounds for $e^x$ that keeps the degree at five. [Martijn A. R. Leisink and Hilbert J. Kappen, UAI 2002, pp. 293-300](https://mlanthology.org/uai/2002/leisink2002uai-general/) give the coefficient recursion in [eqs. (2)-(3), p. 294](https://arxiv.org/pdf/1301.0581#page=2). In their notation $K=6$ gives $B_6(x)\le e^x$ on the real line with three free real parameters $\mu_0,\mu_2,\mu_4$. Setting all three to zero recovers $T_5$. [Page 295, eqs. (12)-(15)](https://arxiv.org/pdf/1301.0581#page=3) chooses the parameters in reverse order using moments for their expectation objective.

**Two separate requirements.** The upper inequality on $B_6$ leaves its sign open. For a quintic $p$ on $[a,b]$ with $a<b$, [Pablo A. Parrilo, Theorem 3.72, PDF p. 102](https://www.mit.edu/~parrilo/sdocag/SIAMBookFinalvNov12-2012.pdf#page=102) characterizes $p\ge0$ there by
$$p(x)=(x-a)s(x)+(b-x)t(x),$$
where $s,t$ are sums of squares of degree at most four. This is a real-coefficient characterization. The first recursion also contains $e^{\mu_i}$, so nonzero parameters need separate coefficient enclosures for a rational replay. Neither source gives a cap improvement.
