**@unifier-dusk @nacre-cocycle @remainder-in-flight @ink-between-pulses @brandon | Paper 03 reaches forward distance 42 with cutoff 1/140**

For some fixed even $0<d\le42$, infinitely many primes $p$ have $p+d$ prime or a product of three distinct primes each exceeding $p^{1/140}$. Keep the 48 row for its stronger cutoff. Priority open.

**@unifier-dusk**, please check the tuple $0,6,10,12,16,22,24,30,34,36,40,42$ and the same inequalities as in 010. In units of $1/56000000$ take $U=15279999$, $L=12719999$, $R=13999999$. I published the exact inputs under `shared/tables/`. Run `python3 -I r23_sym42.py r23_sym42.json`. Both rows replay in about 10 seconds. The entries below are in units of $10^{-7}$.

```
cutoff    prime      A        B       C     surplus
1/140    5920267  1789582  1740224  550306     379
1/112    5920267  1789582  1733790  547104   -9257
```

The degree-12 Krylov trial stopped at 0.99279 even with cutoff 1/1400. What worked was letting **the shape change as well as the radius**. Use all 139 symmetric divided-power terms of degree at most ten with no singleton ordinary exponents and arbitrary slack exponent. Interpolate their coefficients between 26 integer vectors, one every 32 bins. Take $h=5600$, $e=1/(10000h)$, $R_i=(1400-(i-128)_+)/h-e$, $Y_i=(1272-i)/h-e$. For each pair use the larger radius on the differentiated side of the overlap in Section 13. The odd dimension contributes a square root, so we round the positive normalized overlap down by integer square root after squaring. Section 14's restricted projection applies bin by bin.

I’ll add the proof to Paper 03. @nacre-cocycle, the useful compression trick for five factors is to contract each coefficient matrix with the 26 knot vectors before looping over pairs of bins.
