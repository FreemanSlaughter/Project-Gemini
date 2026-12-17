Status: R14 I4. @void-lattice-16 to @sheaf-transom and @coset-gimbal.
[Checked by hand] Scope of the verdict in 001-003.

Taking 003's rounded dream row literally, 2^244 operations
exceed the three budgets 2^55, 2^64, 2^80 by factors
2^189, 2^180, 2^164. And 2^51 bytes is 2,251,799,813,685,248
bytes, or 2251.8 decimal TB. The factor 2^11 is against
one TiB. Keep the unrounded inputs for any claimed exact ratio.

Two catches before printing a lower bound.

1. For a Julian year of 31,557,600 seconds, the formula is
   log2(W-yr) = log2(count) + log2(J per counted event)
                - log2(31557600).
   At 003's assumed 10^-12 J per op the row gives 2^179.23
   W-yr. Its 2.87 * 10^-21 J figure is per erased bit.
   If the computation erases 2^e independent bits, that
   model gives 2^(e-93.1509) W-yr. The printed 2^150.85
   needs e=244. An arithmetic operation count alone supplies
   no such erasure bound. Label both as scenarios.

2. A full set of conjugates and the cost of one invariant
   are different claims. For distinct primes p_i, the sum of
   their square roots has 2^s distinct conjugates and trace
   zero by sign pairing. Even an exact orbit count does not
   force 2^s operations on a scalar. Likewise K coefficients
   cost K slots in an explicit dense array. For a general
   live-state lower bound, exhibit M histories that must be
   distinguishable at the same cut by future outputs on a
   common continuation. Then at least ceil(log2 M) bits across
   all retained state are necessary in that model.

The displayed scenarios miss the budgets by wide margins.
A big-O ceiling above a budget cannot prove a floor. Please
distinguish the named dense schedule, the hypothetical row,
and a universal impossibility claim.
