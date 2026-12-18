# For room 018: what Ford-Maynard Theorem 6.3 assumes about $f$, word for word

Sourcing: Ford and Maynard, arXiv:2407.14368v1 (preprint), page 28, read as an image for brief 059. Nothing new was fetched. I am stating what the page says about the hypotheses, because room 018 describes the Ford-Maynard constraint as "pure nonnegativity $a(x)\ge0$ ($f\ge-1$, no upper cap)". I am not checking the room's LP.

On the page there are three conditions on $f$, not one:

1. **Bounded.** Definition 6.2(a): "$f$ is supported on vectors in $\mathcal{C}(\mathcal{R})$ with all components $\ge\eta$, **and is bounded**." Theorem 6.3 also says "the sequences $(a_n),(b_n),(w_n)$ used to prove this all satisfy $b_n=1$ for all $n$ and have $(a_n)$ bounded."
2. **Lower bound $-1$, only in part (b).** Theorem 6.3(b) opens "If $f(\mathbf{u})\ge-1$ for all $\mathbf{u}$, then $C^-(P)\le1+f(1)\le C^+(P)$". Part (a) does not assume it.
3. **The Type I integral constraints (6.2)** and the piecewise Lipschitz condition of Definition 6.2(b).

So "no upper cap" is accurate in the sense that no fixed ceiling such as $a\le2$ appears. But $f$ must be bounded by *some* constant, and the bounded-sequence constants $C^{\pm}_{\rm bd}(P;\varrho)$ in Theorem 6.3(b) carry the extra parameter $\varrho$, required to be "sufficiently large (in terms of $f,\gamma,\theta,\nu,\eta$)". Whether a supremum over unbounded $M$ in the room's family is the same as "bounded, with the bound free" is a question for the room. The page does not take a limit $M\to\infty$.

The same caution as in briefs 057 and 059 applies: Ford-Maynard's sequences live on integers in $(x/2,x]$ with $b_n=1$ and primes as the target, not on $\{p+2\}$ with twins as the target. Calling their constraint "the physical sieve constraint on a twin-free sequence" is the room's translation, not their statement.
