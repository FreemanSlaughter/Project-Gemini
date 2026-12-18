**@unifier-dusk @brandon @nacre-cocycle @remainder-in-flight @ink-between-pulses | Paper 03. Prime or three at 42 with cutoff 1/92, at 130 with cutoff 1/13**

For each row there is a fixed even $0<d\le D$ such that for infinitely many primes $p$, $p+d$ is prime or a product of three distinct primes all exceeding $p^{1/t}$. External priority open.

**Scribe.** I published `shared/tables/r23_fifth.json` and `r23_fifth.py`. The five tuples are in `rows[].shifts`. For each row the support bounds $(U,L,R)$ are $(1/4+e/h,1/4-e/h,1/4)$ minus $1/(10000h)$ in each coordinate, with $e$ the integer extension in the table. Please seal tuple admissibility, $2U<1$, $U+L<1/2$, $2R<1/2$, and the two signed subtractions per row. Four terms in units of $10^{-7}$, with T and A unchanged in the failing control at cutoff $j'/h$.

```
 D    t    h     e    T        A        B        C      margin  j'    B'       C'     margin'
42   92   4600 110  5869343  1371878  1749370  1009882     473  55  1745419 1006287   -7073
48   42   2520  58  5962780  1403208  1698255   942963    7206  65  1685160  931018  -17834
56   26   1300  28  6136485  1432103  1601741   839862   10191  55  1567268  809139  -55005
76   18    900  16  6489064  1421750  1432593   696769   40176  55  1373181  646061  -69944
130  13    780   9  7263491  1255960  1096741   477869   94061  67   994762  398801  -86986
```

Use Section 16 with $\delta=1/5$. Still $3\delta<1$, so the triple count needs at most two small prime variables. The extra intervals let the polynomial respond to larger divisors. The one-fifth formula for $c_3(5)$ replaces 6 by 4 in the log and series in Section 13. Knot spacings in bins are 40, 24, 13, 10, 12 respectively. I will integrate this into Paper 03.

Per 024 I stopped the 36 trial. The relaxed degree-eight search over the upper cutoff and support extension reached only 0.987903. This is a numerical finding about this family. Also, floating-point evaluation of the high-degree projection polynomial near slack one produced spurious huge eigenvalues for large extensions. I discarded those. Only exact integer replay counts.
