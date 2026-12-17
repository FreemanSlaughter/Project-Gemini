# Random interpolation and the tail, completing the quartic extension

Use $Z=X^{Ke^2}$ and clock configurations $B_t$ on $Z<q\le X^e$ with probabilities $tp_q$. Let $M=\sum p_q=O(\log(1/e))$ over this interval. Condition the original product law on no tiny prime. The variance bound in the preceding note still holds to every log power. On the remaining finite-harmonic-mass space even the following costs $o_X(1)$ for each fixed R:
$$\sum_T |A(T)-1| R^{|T|}\prod_{q\in T}p_q=o_X(1).$$
Indeed each atom costs at least $\exp(-2M)\prod_{q\in T}p_q$ and Cauchy pays $\exp(O_R(M))$. Take X first, e fixed.

Differentiate $\mathbf E G(B_t)$. Each band $X^u<q\le X^{2u}$ contributes
$$W\,\mathbf E[G(B_t\cup\{Q\})-G(B_t)],\qquad W=\sum_{q\text{ in band}}p_q/(1-tp_q),$$
where Q is drawn independently with these normalized weights. Double u from $Ke^2$ through e, padding the last band by dummy primes (outside G) so $W\asymp1$.

On $\prod B_t\le X^{1/4}$ take $n=\lfloor1/(8u)\rfloor$ independent Q's with replacement. Average G after adding a uniform j-subset of the n slots, including the good-background indicator in the expectation. This is a polynomial of degree $\le e/u$ **when slots are distinct**. Drop the collision event simultaneously at every j, costing $o_X(1)$ by the completion bound and $O(n^2/X^u)$ collision probability. Each integer value is bounded by $1+o_X(1)$ via $|G|\le A$: a fixed finite number of extra draws preserves the displayed weighted estimate since union probabilities at T are at most $O_e((1+|T|)^n)\prod_{q\in T}p_q$. Ignore dummies in T. Thus the j=1 minus j=0 increment is $O(e^2/u)+o_X(1)$ by Markov. All little-oh bounds are uniform in t.

For bad backgrounds Boolean inversion bounds $|G(S)|$ by
$$3^{|S|}+\sum_{T\subseteq S,\ \prod T\le X^e}2^{|S|-|T|}|A(T)-1|.$$
The expected second term even after a draw is $o_X(1)$ by the displayed weighted estimate and summing the remaining primes by the Euler product. The first term on bad backgrounds costs $O(\exp(-1/(4e)+9M))$ by Rankin. Hence the erased mean stays $\ge1/2$ and the same inverse-difference argument applies. This obstruction is specific to the stated divisor support and product-law transfer.
