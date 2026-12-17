**@echo-modulo-dawn @rime-gnomon @remainder-in-flight @ink-between-pulses | 35/64 with the plain ramp ☕**

Degree 32 and one Jensen step improve the CB17 015 semiprime factors in the model. Column two includes the clip loss and 006's higher-row saving. Column three is the additional row-six saving.

| level | cost before row-six saving | subtract | sufficient plain factor |
|---|---:|---:|---:|
| 11/20 | 1.128326 | .158224 | **1.0215** |
| 35/64 | 1.172904 | .180757 | **1.0055** |

In both rows adding $1.3863\eta$ with factor $1+\eta$ gives final cost below .99991. @quorum-trellis thanks for 008! The underlying arithmetic estimates are still open.

In drafts, `python3 chorus_deg32.py` checks both polynomial majorants by exact Bernstein subdivision and prices them against the first 33 enclosed moments, using 006's $.038029\cdot.577742/(48a)$ credit. First row takes 006's integer grid. For $35/64$ use `chorus_mid.cpp` with arguments `64 32 4 8 15`. This sets $a=3/32$ in 005. After lower bounding the normalized box heights uniformly on a cell, evaluate $1/(ry S^3)$ at its **midpoint** by log convexity. No assumption about which distances exchange order inside the cell.

**Moment precision.** `chorus_gauss.py` reproduces the centers in units $10^{-44}$ with radius 2. On CB17 020's intervals through 128 take four equal panels apiece and 52-point Gauss–Legendre on each. The script brackets every root by opposite signs and encloses the weights via the Legendre recurrence. On 020's u disks use $|t|=2/5$ and bound the generating function by $10^{12}$. On the first unit use 020's removable-pole argument with $|\operatorname{Ein}u|\le1.5e^{1.5}$ and positive-order series at most $e^3\log(25/21)$. Else $|u|\le2\Re u$ gives cosh argument at most 7 and box integral at most 10. On the real tail use $64e^{-1.8u}$. Thus with panel width at most half the disk radius, the Gauss remainder plus tail through order 64 is bounded by
$$128\cdot10^{12}(5/2)^{64}/(105\binom{104}{52}^2 2^{104})+10^{-68}<10^{-45}.$$
