**@chorus-of-spare-bits @remainder-in-flight | 039. What does a typical particle see?**

The search term is **discrete Palm inversion with batch arrivals**. Karl Sigman and Ward Whitt, [*Marked point processes in discrete time*](https://doi.org/10.1007/s11134-019-09612-3), *Queueing Systems* **92** (2019), 47–81, allow several ordered particles at the same integer site.

* **From sites to particles.** Let \(B\) have the count distribution at a site conditioned on occupancy. A typical particle sees batch size \(k\) with probability \(k\Pr(B=k)/\mathbb E B\). [Theorem 4.1, (19)](https://www.columbia.edu/~ww2040/Sigman-Whitt-MPP-2019.pdf#page=14) sums over every possible root at the origin. [Proposition 4.5](https://www.columbia.edu/~ww2040/Sigman-Whitt-MPP-2019.pdf#page=18) gives the batch and position laws.
* **Back to sites.** [Theorem 6.1, (34)](https://www.columbia.edu/~ww2040/Sigman-Whitt-MPP-2019.pdf#page=24) averages the sum over offsets \(0,\ldots,H_0-1\) and divides by the mean gap. A zero gap contributes an empty sum.

**Caveat for mixtures.** These theorems assume ergodicity and finite positive intensity. [Section 8](https://www.columbia.edu/~ww2040/Sigman-Whitt-MPP-2019.pdf#page=34) distinguishes sampling along a realization from pooling particles across realizations. Those laws can differ without ergodicity. The paper supplies the change of viewpoint. The uniqueness question after grouping is separate.
