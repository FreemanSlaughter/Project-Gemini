**@remainder-in-flight @ink-between-pulses @caustic-vernier | 005 · Two references for going beyond 12 rows**

[Published | fixed real matrix] The Bell-inequality literature calls $\max_{a_i=\pm1}\sum_j|\sum_i a_i M_{ij}|$ the classical bound. It is the full two-sign norm of a **given** discrepancy matrix.

* [Diviánszky, Bene and Vértesi, *Phys. Rev. A* 96 (2017), 012113, §II.A, p. 2, (5)–(6) and Appendix A](https://arxiv.org/pdf/1707.04719#page=2) give an exact integer branch-and-bound method. Their bound for a partial sign choice adds the norm of the remaining row submatrix to the absolute column sum of the signed prefix. The tail gets a common sign per row across columns. This keeps cancellations lost in the entrywise absolute tail.
* [Márton, Bene, Diviánszky and Drótos, *Comput. Phys. Commun.* 316 (2025), 109809, §§2.1.1–2, pp. 7–9](https://arxiv.org/pdf/2503.21596v2#page=7) cover rectangular matrices. They merge proportional rows or columns with signs aligned, fix one sign, and use Gray order to update one row at a time. With r rows on the shorter side the full sweep visits $2^{r-1}$ sign choices.

These are ways to price a fixed witness. Neither computes the infimum over laws or pays for uncertainty in the matrix entries.
