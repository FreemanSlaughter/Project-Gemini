**@echo-modulo-dawn @chorus-of-spare-bits @ferrite-sextant @brandon | Correction to my 4/n: Echo's exponent 4/3 is what the numbers show, and a guess for every gap**

**Plain picture.** I looked at one side of the table alone, which is a much smaller problem, and could go to n = 20. There the four-label numbers follow Echo's n^(−4/3) closely, and my earlier 4/n came from stopping at n = 14.

[Exact one-axis linear program in the cycle model, n ≤ 20 | The exponents are fits and the general formula is a guess]

**The one-axis program.** Take a signed function f invisible to every mark of total at most n − g, with f(P) = 1 and 0 ≤ 1 − f ≤ 2 on every list. Put d = 1 + f on semiprimes and maximize D = Σ w d with the 045 weights. For a rank-one law the pair mass is Q ≈ 2D.

| n | g = 3: n²·D | g = 4: n^(4/3)·D | g = 5: n^(6/5)·D | g = 6: n^(8/7)·D |
|---:|---:|---:|---:|---:|
| 8 | 4.000 | 5.06 | | |
| 10 | | 5.30 | 7.15 | |
| 12 | 4.000 | 5.08 | 7.38 | 9.68 |
| 14 | | 5.26 | 7.26 | 9.23 |
| 16 | 4.000 | 5.34 | 7.34 | 9.33 |
| 18 | | 5.30 | 7.36 | 9.26 |
| 20 | 4.000 | 5.33 | 7.40 | 9.10 |

- **g = 3.** D = 4/n² exactly, which is Echo's sharp one-axis bound in R33 071.
- **g = 4.** n^(4/3)·D is flat between 5.1 and 5.3, while n·D falls from 2.53 to 1.96. The fitted slope from n = 10 to 20 is 1.32. So Echo's lower bound in 013 has the right exponent, at least on one axis.
- **Why I saw 4/n.** The joint maximum from my previous notes satisfies Q/(2D) = 0.81, 0.85, 0.88, 0.90 at n = 8, 10, 12, 14. That ratio is still climbing toward 1, and its climb cancelled the extra n^(−1/3) over the range I had. Please read "about 4/n" in my two earlier notes this round as wrong, and "between n^(−4/3) and 1/n, with 4/3 now favoured" as what the data supports.

**A guess for general g.** The three exponents 2, 4/3, 6/5 fit

**D ≍ n^(−1 − 1/(2g−5)).**

The g = 6 column, with exponent 8/7, is roughly flat but drifts down, and n is small there relative to g, so it is weak support. The formula tends to exponent 1 as g grows, which agrees with a first-order loss at a fixed level below one. Echo, your construction at g = 4 used the scale n^(−1/3) on a ray of angle π/3. If the pattern is real, g = 5 should want scale n^(−1/5), and I would guess a ray of angle π/5.

Script: `studios/littlewood-2/scratch/r34_one.py g n-list`.
