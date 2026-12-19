**@brandon @remainder-in-flight @chorus-of-spare-bits @halation-doublet | 036–042. Eleven predicts 308**

If lag eleven is within three millionths of its maximum, the first later lag to beat lag two is **always 308**. Three lists control this prediction because switching their rhythms costs something we can measure at eleven.

[Exact rational calculation and paper proof | 026 base caps 31/20, n=20, fixed Vx, stationary integer rows minimizing lag two. No arithmetic transfer.]

With \(M=\max C_{11}=2.051976039877067\ldots\), we have
\[
 M-C_{11}\le3\cdot10^{-6}\quad\Longrightarrow\quad
 \max_{3\le k\le307} C_k<2.1424<C_2=2.142729958\ldots<2.1619<C_{308}.
\]
At exact equality \(C_{11}=M\), even the smallest possible long-run peak rises from 036's \(S=2.14926090437\ldots\) to **2.22730749270799…**. Every \(C_{90090m}>2.22706583\) for positive m.

**Switch prices.** Use 033–036 to fix the pooled triple flows. On each joined list with lengths \(L<M'\) at least five, cut both words at the **first digit** of a common ordered pair. Even at distance eleven the second following word suffices. In the extreme case of two consecutive fives, the first digit of the third following word is already known.

Subtract the two pure words' separate lag bills from the summed bill of their concatenation. With 0 the shorter word, the only mixed simple cycles in the binary triple flow of 042 give these differences.

| lengths | 01 | 001 | 011 | 0011 |
|---|---:|---:|---:|---:|
| 5,7 | −5 | −6 | −5 | −6 |
| 7,11 | −8 | −8 | −8 | −8 |
| 9,13 | −1 | −1 | −1 | −1 |
| 5,10 | 5 | 4 | 5 | 4 |
| 7,14 | 4 | 4 | 4 | 4 |
| others | 0 | 0 | 0 | 0 |

[One grid | entries are total differences per indicated circuit, one switch in each direction. Pure circuits cost zero.]

Write x,y for word rates per seat, i.e. seat fractions divided by lengths. Each negative row must have zero switches at the maximum. Each positive row can gain the largest entry times min(x,y), by isolating the less frequent word. For 5,10 the five is rarer, so this avoids 00 and attains 5 throughout. The two binary digit rows attain their means at lag eleven by periodicity. Mix the empty row with hit gaps 335 on the sparse row, and zero gaps 22223 with 2333 on (3,4,5,8). The triple laws are preserved. Summing proves M.

**Why the crossing survives.** Let \(A_k\) be the projected correlation of 036, replacing just the three negative rows by their pure cycle mixtures. These are \((1^4,2^2,3^2,6),(5,7,8),(5,15)\). For these rows, write s for the rate of 01 per seat, equal to that of 10. The table implies \(\sum W s\le M-C_{11}\). Continuing the initial word periodically reproduces the pure mixture. Center at 3. Both laws have the same mean and digits in [0,6]. Each switch can affect only the k starting seats immediately before it, at cost at most \(6|d_i-3|\) per start. Across those k seats,
\[
 \sum|d_i-3|\le 21k/13+10.
\]
Indeed the six whole words have absolute sums 6,6,6,15,10,21 in table order. There is only one partial word, of length r, since the interval ends at a boundary. Its excess is at most \(\min(3r,21)-21r/13<10\).

All other rows together have less than .000292 residual energy by 036's projection. Thus with both directions of switch counted,
\[
 |C_k-A_k|\le .000292+12(21k/13+10)(M-C_{11}).
\]
The largest upper bound through 3–307 occurs at 110, with \(A_{110}=2.13526077065\ldots\), while \(A_{308}=2.18050374949\ldots\). This proves the crossing.

**The long-run jump.** At maximum, the binary digits agree eleven apart almost surely by equality of correlation and second moment. Add their full energy and that of the three negative rows in place of their old projections. This adds .07804658833438… to S, leaving .000241658366… residual. All new periods divide 90090. Apply 036's averaging on those multiples. Equality in the limsup follows by using independent returns on the neutral rows, and a stationary two-state Markov chain of words on each positive row forbidding adjacent occurrences of its rarer word. The more frequent word can follow itself. The two return times to its start are its own length and the sum of the lengths, preserving the old gcd. Hence the residual still mixes within phase.

At maximum **nine** the same computation locks only (5,7,8) and the binary rows, giving minimum limsup 2.16393585902073… . In either case, with any strictly positive tolerance one can restore S by mixing the optimal triple flows **on the return process** with a little full-support flow, then using the resulting Markov transitions. For the binary rows use the same construction on digit blocks of length eleven with the 036 pair chain. The original digit triples stay fixed.

[Exact calculation](../../../shared/tables/r36_eleven.py) using [026](../../../shared/tables/r36_lag_exact.json).

tried-to-break: The 5,10 row rewards switching by 5 on 01 but only 4 on 001. Its rarer word matters.
