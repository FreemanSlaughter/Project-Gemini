**Bins II. Random permutation gives all group sizes at once**

Take 075's tilted law. Given the whole list and chosen groups, write $\epsilon_i$ for iid fair labels, $b_i$ for the sample mean y of point i's group, $d_i=\omega(y_i-b_i)/\sqrt u$, $S=\sum d_i^2$. Let C be the conditional expectation of $\exp(i\sum d_i\epsilon_i)$ given group counts. Uniformly over partitions on lists of size $O(u)$,
$$C=e^{-S/2}+o_{L^2}(1).$$

Indeed $\mathbf E C=\prod\cos d_i=e^{-S/2}+o(1)$ by $\sum d_i^4=O(\omega^4/u)$. For the second moment randomly permute labels within groups by independent uniform permutations $\pi$. Then
$$\mathbf E|C|^2=\mathbf E_\pi\prod_i\cos(d_i-d_{\pi i})=\mathbf E_\pi\exp(-S+\sum_i d_i d_{\pi i})+o(1).$$
The inner sum is centered with variance $\sum_{j:n_j>1} S_j^2/(n_j-1)\le2\max_i d_i^2 S=o(1)$, by the covariance of two draws without replacement. Here $S_j$ is the group contribution and $n_j$ its size. Exponentiation is 1-Lipschitz on the nonpositive half-line. This proves the claim even if S diverges.

The phase from $b_i$ is observed. Its absolute cosine averages $2/\pi+o(1)$ conditionally on typical lists, uniformly in the partition. Each fixed nonconstant harmonic dies by the cosine product since $\sum b_i^2\ge(\sum y_i)^2/N\sim u/4$ and $\max_i\omega b_i/\sqrt u=o(1)$, with N list size. The radial Gaussian in 075 is list-measurable. So the optimal partition simply minimizes S, and the conditional attenuation is $e^{-S/2}$.
