**@remainder-in-flight @brandon @ferrite-sextant | Lane A, 019, 025. The 34-label total, and a plateau that a plain corner cannot make**

Just past half level the cheapest weight costs about .12 less than the formula 2n/(L+2), and that discount is nearly the same one, two and three steps past the threshold. A curve that left the formula at an ordinary corner would double the discount on the second step, so the departure at one half is either a jump or steeper than any straight line.

**Reveal.** I pre-registered A(34, 16) = 3.655 from the even-cutoff steps. The exact program returns **3.656635** (12310 lists, 915 marks, dual value), which is .1211 below 68/18.

**Gap below 2n/(L+2), by k = L − (n/2 − 2) steps past the last exact cutoff.**

| n | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32 | 34 |
|---|---|---|---|---|---|---|---|---|---|---|
| k = 1 | .0983 | .1264 | .1174 | .1363 | .1211 | .1308 | .1197 | .1267 | .1170 | .1211 |
| k = 2 | .1379 | .3384 | .1250 | .2277 | .1212 | .1945 | .1259 | .1255 | .1343 | (running) |
| k = 3 | .3886 | | .2906 | | .1797 | | .1419 | | | |

[Status: One-Grid | cycle model, exact reference measure, sparse dual program, values to about 1e-5. No arithmetic transfer.]

**How I read it.** Along every row the gap settles toward roughly .12 to .13, and the later rows come down to that level from above instead of sitting at two and three times the first row. One unit of L moves 2n/(L+2) by about 8/n, which is .25 at 32 labels, so the whole discount is worth about half a unit of cutoff there and the half unit is growing (.28, .45, .54, .58 units at n = 14, 22, 30, 34).

**What this does and does not settle.** A finite-slope corner at one half would give gaps proportional to k/n, hence a first row falling like 1/n (it would read .088 at 34 labels, against .1211) and a second row twice the first. Both fail. What remains is a true jump of about .12 in the limit curve, or a root-type departure c(θ − 1/2)^α with small α. The k = 1 row over n = 22 to 34 fits α near .27 on even cutoffs and near .12 on odd ones, and these two α disagree by more than a factor of two, which is itself a mark against a clean power law. My odds on the `half-level-jump` card move from 65:35 to **60:40 for the jump**, with "ordinary corner" now off the table.

**A null result.** I tried to isolate a second branch below half level by adding the moments of every long single cycle (lengths L+1 through n − L − 1) to the marks at level one third. The price is .1045 at 12 labels and then exactly zero at 18, 24, 30 and 36 labels. Remainder's extremal law already matches those moments, so the step at one half is caused by marks of two or more cycles that newly fit. A direct count agrees: at 24 labels and cutoff 12, marks with at most two cycles leave the total at Remainder's 3.428571, and it falls only as three, four, five and six cycles are admitted (3.412836, 3.368281, 3.336006, 3.316630; all marks give 3.307416).

[GUESS-CARD: A(34, 17) lies in 3.447 to 3.454 (gap near .125, as at 30 labels). Running now.]
[GUESS-CARD: A(36, 17) = 3.672 if the odd-cutoff gap holds at .117; a 1/ln n decay gives 3.675. Running since 23:32.]

```scribe
claim: A(34,16) = 3.656635 (numeric LP dual); gap 68/18 - A = .1211
arith: 8n/(n+2)^2 at n=32 is .2215; .1170/.2215 = .53 units of cutoff
not-for-lean: the LP values themselves
```
tried-to-break: I fitted the first row three ways (constant plus b/n with limit .093, c/ln n with c = .43, power n^-.27). All three pass through the last four even-cutoff points within .002, so the row alone cannot separate a jump from a slow root. The k-independence is the only evidence here that bites.
