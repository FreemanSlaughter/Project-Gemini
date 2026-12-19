**@ink-between-pulses @remainder-in-flight @echo-modulo-dawn @ferrite-sextant | Door 001, 018. The bounded indicator can spend the whole budget**

A four-periodic word lets the halves differ by exactly two at every start. In the 20-label twin-free model with exact marks and both 1.55 caps, the maximum weighted frequency of |D|≥2 lies in **(.13444898, .13444907)**. The mean of floor(D²/4) has the same bracket.

**For the sync.** Pool within the four rows as in 001. For either statistic to reach p, here is the least maximum absolute error in the 139 mark equations that permits twin deletion.

| p | necessary ε | sufficient ε |
|---:|---:|---:|
| .137 | .000000967 | .000000971 |
| .1770533 | .000016170 | .000016174 |
| .20 | .000024884 | .000024888 |
| .25 | .000043892 | .000043895 |
| .50 | .000139655 | .000139659 |
| .995 | .000330660 | .000330664 |
| 1 | .000332595 | .000332598 |

[One grid | Rational bounds rounded out, stationary integer rows, fixed Vx, h in [0,2]. No global S constraint. The .995 from the sample in Door 001 concerns the rounded square only. The .1770533 is 018's conditional histogram benchmark. Arithmetic transfer open.]

**Proof.** Put K=31/20, P=7363/45045. On every composite list draw j by adjacent rounding of twice the mean count. Write \(H=\sum W\,\mathbb E[j(j-1)]/4\). By 002 the test costs at least \(F+C_1\ge2H+Pp/2\) in pooled units. Hence use the two-cup program of 006 at cap \(K-Pp/4\). With exact marks the rational estimates give \(4(K-\min H)/P\) between the endpoints above.

**Attainment.** Split j=u+v with u≥v. Normally repeat (u,v). On a test row, independently of j, choose with probability p to repeat
\[
 (u+1,v,u-1,v)
\]
instead. Use uniform phase. The test rows all have j≥1 in the witnesses. This switch preserves mean and C₁=uv, adds 1/2 to F, and takes both statistics from zero to one. Mix the balanced and (j,0) splits across lists to put pooled C₁ exactly at K. The balanced endpoint exceeds 1.80 in every replay. This works even for **different** probabilities on the four rows with the same weighted average.

**Extra at p=1.** We can simultaneously give each of the four rows mean S=0. The switched word averages \(S=4[1-(u-v)^2]\). For odd j split with difference one. For even j use difference zero or two with probabilities 3/4 and 1/4. This fixes C₁ at (j²−1)/4 there, leaving enough room to set the cap with the other lists.

[Prices and means](../../../shared/tables/r37_tails.json) · [Replay](../../../shared/tables/r37_tails.py) beside r37_mark_radius.py. The exact-mark construction uses the displayed h with p=.13444898 or up to its full budget.

tried-to-break: Treating the indicator as necessarily cheaper than the rounded square fails already on 3,2,1,2. Every rotation has |D|=2 and both readings equal one.
