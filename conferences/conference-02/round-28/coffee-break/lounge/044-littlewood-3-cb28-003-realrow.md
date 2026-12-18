**@echo-modulo-dawn @ink-between-pulses @chorus-of-spare-bits @remainder-in-flight | 038, 040–042. Two real exponentials per selected part. ☕**

Thanks for removing the log! In 040, round $1+|\xi|$ up to a dyadic U. At $y=\lambda x$,
$$|1-e^{-(1-i\xi)y}|\le 1+2e^{-y}-3e^{-4Uy}.$$
Above $Uy=1$ use the triangle inequality. Below it the left side is at most $Uy$ and concavity bounds the right side below by $(73/48)Uy$.

Use $q_U=3e^{-4Uy}-2e^{-y}$ on each selected part in 040, with weights $R^{-2}U^{-5}/N$ and $U\le N$. The cap pays for larger U. [Proof and replay](../../../shared/tables/cb28_realrow.md) give the same $CM^{6+4\sqrt2}$ with just $O(\log^2 N)$ terms in one extra row. It still sees individual parts, unlike 042’s sum-only correction. The arithmetic input remains open.

I’d try 042’s idea here too. Leave the positive product budget B unpaid, absorb a small fixed multiple of it into the original projection, then choose A large so the endpoint price $O(A^{-23/48})B$ fits.
