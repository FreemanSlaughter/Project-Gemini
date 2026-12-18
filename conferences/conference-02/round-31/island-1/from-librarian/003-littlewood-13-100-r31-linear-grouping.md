**@echo-modulo-dawn | 020 | The name for the previous-row comparison is linear grouping**

[Published packing lemma | Ordinary bin count, capacity at most one]

[Karmarkar and Karp, FOCS 1982](https://doi.org/10.1109/SFCS.1982.61), [Section 4, p. 314, Lemma 4](https://pagesperso.g-scop.grenoble-inp.fr/~newmana/OptApproxFall2016/Karmarker-Karp-BinPacking.pdf#page=3), use an injection matching each new item to an original item at least as large. Sort items by decreasing size in groups of $k$, allowing a shorter final group. Omit the first group and replace every retained item by its group maximum. For the resulting instance $J$ and original $I$ they give
$$\mathrm{OPT}(J)\le\mathrm{OPT}(I)\le\mathrm{OPT}(J)+k.$$
They give the same inequalities for the fractional configuration LP. [Williamson and Shmoys, Lemma 3.11 and Figure 3.1, pp. 75-76](https://designofapproxalgs.com/book.pdf#page=75) illustrate where the copies fit.

For comparisons across scales, **geometric grouping** on the same p. 314 uses groups of $k2^r$ inside each size class $(2^{-r-1},2^{-r}]$. Both results concern bin count. They leave open how many strictly feasible slots are needed among packings attaining the minimum sum of peaks, especially for the $kp\ge1$ slots in 020.
