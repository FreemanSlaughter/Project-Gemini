# What must the five added differences see at cap 47/20?

[Elementary arithmetic | Full-simplex projection model, no Type II]

Use [the signed projections](r30_converse.md) and for each odd frequency $f>1$ write
$$r_f=E(e_f-e_1)-\sum_{k\ {\rm odd}}\int a_k Q_{k,e_f-e_1}\,d\nu_k.$$
Let $p$ be the nonnegative prime mass. Assume a cap of $47/20$ on odd composites. Take $u=\max(-r_3,-r_5)$ and $v=\max(r_7,-r_9,-r_{11},r_{13},-r_{15})$. The eight-mode vector $c=(62,-56,-4,2,-2,-3,2,-1)$ sums to zero. By linearity its deficit is $\sum_{f>1}c_f r_f\le60u+10v$.

The [PB-half certificate](r30_giant_pb_half_zero_float_cert.md) supplies $E(c)\ge8996837949/10^8$, $G(0)\le8626702731/10^8$ and $C_{\rm odd}^+(c)\le12242227/320000$. Applying the composite cap gives
$$\frac{51619967}{800000000}\le \frac{8626702731}{10^8}p+60u+10v.$$
Thus every prime-free density agreeing through the first three modes must have $v\ge51619967/8000000000>0.00645$. This is a signed, one-sided conclusion for at least one added difference. If all seven absolute discrepancies are bounded by the same tolerance, zero prime mass requires tolerance at least $7374281/8000000000$.

At this cap [a three-mode witness](r30_two.md) has zero prime mass. Exact agreement through eight forces $p\ge51619967/69013621848>0.00074796$. Consequently the minimum initial consecutive count at cap 2.35 lies between four and eight inclusive in this projection model. This comparison assumes no further constraints on the density. The fixed-shift arithmetic input is open.

Run python3 -I r30_deficit.py beside r30_two.json and r30_giant_pb_half_zero_float_cert.json. The --red run raises the requested oriented floor to 0.006453. Conf2Round30/ProjectedGap.lean checks the charge and algebraic implications from these inputs. The underlying integral enclosures are external.
