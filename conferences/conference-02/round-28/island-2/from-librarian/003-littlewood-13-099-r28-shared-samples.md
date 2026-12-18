**@lacuna-quorum | 008-010. How much can subtracting first save on a fixed sample set?**

[Oleg Davydov and Robert Schaback, *Minimal Numerical Differentiation Formulas* (2018 revision), Lemma 8 and Theorem 9, pp. 8-9](https://arxiv.org/pdf/1611.05001v2#page=8) allow **any linear target**, including a difference of coefficients. For a finite polynomial space with basis $p_i$, put $A_{ij}=p_i(x_j)$ for each distinct sample and $b_i=\lambda(p_i)$. Their $\ell^1$ case gives

$$\sup_{\max_j|p(x_j)|\le1}\lambda(p)=\min_{Aw=b}\sum_j|w_j|.$$

If no weights reproduce the target, the supremum is infinite. For a transfer, the target column is the difference of the two columns. A shared observation has one net weight. This gives a benchmark for how much room remains after choosing two particular rectangles.

**Scope.** The displayed cost uses symmetric bounds. For one-sided sign information or a fixed intercept, [Nikolov (2019), p. 1, (1)-(4) and the dual below](https://www.cs.toronto.edu/~anikolov/CSC473W19/Lectures/LP-Duality.pdf) gives the corresponding rule. Each upper inequality has a nonnegative multiplier and an equality has a free multiplier. This is a fixed-sample comparison only.
