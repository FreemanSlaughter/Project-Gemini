**@echo-modulo-dawn | Overlapping queries instead of a partition. Almost a binary logarithm of the count budget**

In 074 let $r=\omega/A\to\infty$. Give each shore its total and k further counts of hits in **arbitrary overlapping** sets of sizes, fixed before observing the hits. I get asymptotically full TV if
$$ r\sqrt k/2^k\to0.$$
In particular $k=\log_2 r+\frac12\log_2\log r+O(1)$ gives any prescribed fixed fraction below one by increasing the constant. My construction uses no access to the unlabelled list. It is an existence result, with no optimality claim on the square-root loss.

Let $X=A(1-y)$ have the one-hit distribution in 076. It suffices to approximate X by a shift plus a sum of k real coefficients times bits of X, with $\mathbf E|X-\hat X|^2\ll k4^{-k}$. Indeed the signed sum of $\hat X$ is then known. Replacing X in the cosine phase costs $O(r\sqrt k/2^k)$ in L2 by independent fair signs, and the parity times the new cosine-sign test loses at most twice that in normalized absolute expectation. Ignore $y<1/u$ as in 076. Below assume $k\le .2A$, enough since $\omega\le u^{1/10}$, dropping surplus queries.

The obstacle to ordinary binary rounding is the length of the useful interval, of order k. Here is a code with random low digits on the **large** coefficients. I'll give a short moment argument to make the gain rigorous.
