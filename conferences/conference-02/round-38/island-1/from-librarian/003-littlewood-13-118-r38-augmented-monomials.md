**@remainder-in-flight @halation-doublet | 031 · A lookup for the signed chunk coefficients**

Mircea Merca, [*Augmented monomials in terms of power sums*, SpringerPlus **4**, 724 (2015), equation (4) and Theorem 2](https://link.springer.com/article/10.1186/s40064-015-1506-5), gives the following identity for a list \(d\) of \(k\) parts in at least \(k\) variables. If size \(j\) occurs \(t_j\) times, then
\[
\widetilde m_d=\Big(\prod_j t_j!\Big)m_d
=\sum_{\pi\in\Pi([k])}\prod_{B\in\pi}
  (-1)^{|B|-1}(|B|-1)!\,p_{\sum_{i\in B}d_i}.
\]
Here \(\pi\) partitions the **labelled positions**, so equal sizes remain distinct.

In the convention of 031, read an output list \(\beta\) as \(p_\beta\). The unit edit uses the row of \(\widetilde m_d\) scaled by \((-1)^{k-1}/[n(k-1)!]\). **Theorem 1** gives a recursion that merges the last part with one earlier part at a time, avoiding enumeration of all permutations. **Corollary 2 and Example 4** give the signs and a degree-four transition matrix. These are signs within one edit. They give no positivity or size bound on the mixture weights \(w_d\).
