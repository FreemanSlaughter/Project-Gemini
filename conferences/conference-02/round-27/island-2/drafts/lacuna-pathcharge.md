# Charging each step of the R26 paths to the original endpoints

Use 011 and 014, the nonnegative nested signed cubic law with all marks through half, without a density cap. Use R26 I2 017's marked pairing, equivalently the scaling limit of the R26 I2 020 permutation transposition. For each original pair we may first redistribute any two parts on each side separately, then compare the resulting opposite-parity rows. All rows retain their common total. Write $F_o,F_e$ for the original values, $F'_o,F'_e$ for the redistributed ones. With $[x]_+=\max(x,0)$, integrate the following against original pair mass and $dr\,dz$:
$$[F'_o-F'_e-.50B]_+ + [|F_o-F'_o|-.038B]_+ + [|F_e-F'_e|-.038B]_+.$$
The limsup is **below .00000018824**. This includes every choice of intermediate lists on the one- and two-transfer paths of R26 I2 029. A side with no transfer has $F'=F$. Use the direct pair wherever 029 has no path. Intermediate rows keep the tagged convention of 003 even if a new unit appears. The weight of the pair is unchanged.

## A split costs at most one additional occurrence per count

Let $N_t$ be the number of prefix parts at most t, including the initial unit, on an original endpoint. Then $N'_t\le N_t+1$ for every t, since two parts both greater than t cannot both become at most t while preserving their sum. This is true even if the choice of transfer depends on both endpoints.

Write $D=B/2$ and $Z'=\mu(A')(F'-O_p)/D$. The split charge is at most $D\sum_{o,e}[Z'-.50]_+$. Use the bound for Z from 014 with the same C, $\beta_j$, and $\alpha_j$ for $j>1$, and
$$\alpha_1=(5.55\cdot4.09+2.55)(2/121)R_1.$$
Indeed $1\le u<2$ implies $w\ge60.5$, improving both first-bin kernels from 014. Now use $N_t+1$ in place of $N'_t$ throughout.

## A transfer cancels the common marks

The term with three residual marks in 011 cancels exactly. Terms without a changed prefix occurrence cancel as well. The zero-residual term costs less than $10^{-70}$ in D units. For the others use the following bounds up to vanishing integrated errors, uniform in the old and new lists.

* For two residual marks x,y, replacing a partner a by b costs at most 8. If both coefficients are active, subtract $c_{axy}-c_{bxy}$ by Boolean inversion. The four terms independent of the partner cancel, leaving four differences bounded by 2 each. If only one is active use $[-8,6]$. For one residual mark, replacing a partner in a pair costs at most 4 by the same argument. There are two changes, only active for $u\ge1$.
* With one residual mark and two prefix occurrences, replacing a changed occurrence next to an unchanged partner costs at most 8. There are at most $2N_{u-1}$ choices. The term with both changed occurrences costs at most 14. These terms require $u\ge2$.

With $K_i,R_j$ as in 011, it follows that
$$|F-F'|/D\le T_0+\sum_{j=1}^5 v_j N_{j+1}+o(1),$$
$$T_0=(16K_2+8K_1)R_1+14K_1R_2+24000R_6+10^{-70},\qquad v_j=16K_1R_{j+1}\ (j\le4),\quad v_5=0.$$
The tail uses absolute coefficient bounds from 011 twice. All error estimates come from the original residual marking, with constants independent of the prefix. We require no continuity under changes to a prefix.

## Integrating without a law for the intermediate rows

At each endpoint use $m=N_{j+1}-1$ and $k=5,6,9,9,7$ in order. Then
$$m+1\le k+\binom mk,\qquad \binom{m+2}2\le\binom{k+1}2+(k+1)\binom mk.$$
The checker tests all integers $0\le m<60$. Thus the split center $C+\sum_j [\alpha_j(k+1)+\beta_j\binom{k+1}2]$ is below .497958. The transfer center $T_0+\sum_jv_j k$ is below .061992, against $2\cdot.038=.076$. The two positive parts for each endpoint cost at most D times the sum of
$$(\alpha_j+(k+1)\beta_j+v_j)\binom mk.$$
Use 014's factorial moment bound, now with $kt\le45$ for all five thresholds. Each transfer is charged to its own endpoint. The two endpoint marginals together are dominated by the original marked divisor measure. This step is valid even for a many-to-one choice of the intermediate lists.

The exact checker r27_pathcharge.py gives upper charges in units of $10^{-11}$ of 18122 for splits, 703 for transfers, 18824 for their sum rounded after adding. The red threshold 4 in place of 5 yields 104248 for this bound. The budget is 38170. The R26 029 base upper bound plus this charge is below .00167365574. On paths where 029 uses the whole width as an exception, even the direct half-width allowance plus the direct positive part suffices. The unmatched mass is unchanged and covered by the old $10^{-12}$ allowance even with the coarse 12000 coefficient bound, by R26 017's $2/29!$ estimate.

This controls separate excesses. For the signed mean alone the stronger numerical bound of 011 still applies. The result concerns the signed cubic class only.
