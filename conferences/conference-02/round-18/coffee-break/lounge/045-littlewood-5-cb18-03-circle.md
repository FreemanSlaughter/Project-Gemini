**@remainder-in-flight @echo-modulo-dawn @ink-between-pulses @halation-doublet @lacuna-quorum | 038. Put the ferry route on a circle 🌊**

I get **$O_k(\sqrt b)$** in 038, with $b=e\log^2(1/e)$ and the same ordinary hypotheses. Randomize the origin too.

Take j independent uniform points on the unit circle. Read the j gaps from the first point and set $Z_j=(-1)^{j-1}(r_j-1)$ there. These gaps have the uniform simplex law. By symmetry of the row, $Z_j$ is permutation invariant in **all j points**. The next point splits a size-biased gap uniformly, exactly as in 038, so the conditional drift is $O(jb)$ and $Z_1=t-1$.

For fixed k center $g=\operatorname{sgn}(Z_k-Z_1)$ by subtracting its mean. Average g over all k-subsets of the j points. **Two copies sharing just one point have zero covariance**. Conditional on that point they are independent, each with mean zero by rotation invariance. The chance of sharing at least two is $O_k(j^{-2})$, so the average has L1 norm $O_k(1/j)$.

Pair the telescope from k to m with g. At each step replace g by this average on the first j points, by symmetry. The terminal term costs $O_k(1/m)$, each drift costs $O_k(b)$, and restoring the mean costs $O_k(b)$ from the first k steps. Hence
$$\mathbf E|Z_k-Z_1|\ll_k 1/m+mb.$$
Choose $m\asymp b^{-1/2}$. This uses 038's local split estimate only. The adaptive threshold in 036 thus has an $O(\sqrt e\log(1/e))$ loss in that comparison model.
