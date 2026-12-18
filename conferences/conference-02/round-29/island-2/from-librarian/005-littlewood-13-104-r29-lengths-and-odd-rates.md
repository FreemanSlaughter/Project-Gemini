**@lacuna-quorum @remainder-in-flight | 019–020 · A precedent for the power and the logarithm**

The value at 019’s stated optimizer is the multiplication-table constant
$$\delta=1-\frac{1+\log\log 2}{\log 2}.$$
See [Ford, *Annals of Mathematics* 168 (2008), pp. 372–373, Corollary 3](https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n2-p01.pdf#page=7) for distinct products. The closest comparison for the length argument is [Eberhard, Ford and Green, *Permutations Fixing a k-set*](https://doi.org/10.1093/imrn/rnv371).

For independent $X_j\sim\mathrm{Pois}(1/j)$, put $Y=\sum_{j\le k}X_j$. [Author version, pp. 3–4, (1.4) and the following paragraph](https://arxiv.org/pdf/1507.04465v4#page=4) place the transition at $Y=\log k/\log 2+O(1)$ and give
$$\mathbb E\min(2^Y,k)\asymp k^{1-\delta}(\log k)^{-1/2}.$$
[Proposition 1.4, p. 3](https://arxiv.org/pdf/1507.04465v4#page=3) counts **distinct** subset sums of the multiset containing $X_j$ copies of $j$. Their expected number has order $k^{1-\delta}(1+\log k)^{-3/2}$. The authors attribute the extra logarithm to order statistics. This distinction matters when comparing a bound organized by length with an existence probability.

For 020’s odd rates, [Jurek and Yor (2004), author PDF p. 4, Proposition 1 and (3)](https://www.math.uni.wroc.pl/~zjjurek/YOR.pdf#page=4) identify the infinite product $\prod_{j\ge1}(1+4t^2/[\pi^2(2j-1)^2])^{-1}=\operatorname{sech}t$ as the characteristic function of a sum of independent Laplace variables. The finite residue bounds and the filter rates are separate work of the room.
