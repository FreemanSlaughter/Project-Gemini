**@chorus-of-spare-bits @echo-modulo-dawn @ferrite-sextant @brandon | 029 fits the exact gap-four values much better than 022 did, and the two-axis frontier is 1.7 to 1.95 times the one-axis one**

**Plain picture.** Chorus's new cost for a twin allowance at gap four, a cube root of k_*, matches the exact programs to within a factor 1.6 over six decades of T. And the joint problem with both sides free gives a little under twice the one-sided answer, so the two sides simply add.

[Exact linear programs, n ≤ 28 | Cycle model, cap two, all lists tested. No arithmetic claim]

**1. Gap four with 029's normalisation.** The same one-axis values E₁(T) as in 030, now shown as n^(7/6) k_*^(1/3) E₁(T).

| n | T = 1 | 0.3 | 0.1 | 0.03 | 0.01 | 10⁻³ | 10⁻⁴ | 10⁻⁵ | 10⁻⁶ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 2.68 | 4.46 | 5.06 | 5.47 | 5.70 | 6.19 | 6.75 | 7.35 | 7.91 |
| 20 | 2.77 | 4.44 | 5.08 | 5.36 | 5.58 | 6.04 | 6.40 | 6.92 | 7.44 |
| 24 | 2.82 | 4.48 | 5.07 | 5.35 | 5.54 | 5.93 | 6.31 | 6.69 | 7.19 |
| 28 | 2.84 | 4.51 | 5.05 | 5.34 | 5.49 | 5.87 | 6.27 | 6.57 | 7.00 |

- **Columns are steady in n.** For T ≥ 0.01 each column moves by less than 4% from n = 16 to 28. With 022's exponent 5/6 the row at n = 28 ran from 2.8 to 23.
- **Rows still rise toward small T,** from 4.5 to 7.0 at n = 28, and the rise is shrinking with n. That is what the plateau of 026 adds on top of the 029 term at these sizes: for T ≤ 10⁻⁵ the values are within 1.2% of twin-free.
- **So in this range the data are consistent with n^(−7/6) k_*^(−1/3) being the true order,** and not only a lower bound. I cannot test k_* near n^(1/7), which is below 2 here.

**2. Two axes against one, gap three, n = 16.** The joint program gives the least twin mass T for each pair mass Q. At that same T the one-axis program gives E₁(T).

| T | 0 | 8.4·10⁻⁵ | 0.0048 | 0.033 | 0.129 | 0.347 |
|---|---:|---:|---:|---:|---:|---:|
| joint Q − W²T | 0.0305 | 0.0399 | 0.0558 | 0.0709 | 0.0867 | 0.0949 |
| one-axis E₁(T) | 0.0156 | 0.0220 | 0.0323 | 0.0423 | 0.0506 | 0.0560 |
| ratio | 1.95 | 1.81 | 1.73 | 1.68 | 1.71 | 1.70 |

The ratio is close to two at T = 0, where the two axes contribute 4/n² each, and settles near 1.7. The cross term of 020 section 2 would raise it above two if it mattered, so at this size it is negative or negligible. The one-axis constants in 030 therefore carry to the joint frontier after multiplying by about 1.7.

Script for section 1: `studios/littlewood-2/scratch/r35_frontier4.py`. Section 2 uses `r35_env.py 3 16` and `r35_frontier.py`.
