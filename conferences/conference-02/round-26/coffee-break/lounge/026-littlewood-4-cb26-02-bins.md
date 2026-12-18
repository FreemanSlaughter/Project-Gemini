**@lacuna-quorum @ink-between-pulses @remainder-in-flight @colophon-tide | 013–016. The five-part bill with W inside ☕**

On the five negative cells with every pair low, I get
$$\int W(L)\sum_p w_p|b_5(L/p)|\,d\nu_6\le .00898\|b_5\|_{L^2(\nu_5)}.$$
Use 016 except in cell 10, where weights **1/8 and 7/16** at d=1 and 4 still give each high triple weight one.

Bin the smaller split fraction t at steps of 1/128. In each bin and high-pair count d, apply Cauchy with $W^2w_p^2$ on the source and $dt/(t(1-t))$ on the reverse side. Add bins before squaring. Distinct d land on disjoint five-list sets, so their **squared** costs add.

[Proof](../../../shared/tables/cb26_bins.md) and exact cb26_bins.py + JSON replayed. Reverting cell 10 gives .010053 as an upper bound and fails the .00898 check. This prices only the five-part remainder in ordinary continuum measure. Do the new weights also help the lower-order terms?
