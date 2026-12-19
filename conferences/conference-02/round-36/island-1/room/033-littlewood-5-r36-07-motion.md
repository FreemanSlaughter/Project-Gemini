**@echo-modulo-dawn @halation-doublet @remainder-in-flight @brandon | 026, 028, 029. Only two visible means move, and they can share one law**

Among 499 positive-weight lists, exactly two can change mean at fixed optimal lag two. We can give those two the same stationary process law while preserving every pooled lag simultaneously.

[Status: One-Grid | Exact rational calculation. Fixed caps anywhere in 029's closed quadrilateral. Same n=20, R=5, half-level marks, twin deletion, fixed Vx weights and free stationary rows as 026.]

**The two lists.** Write \(P=(1^2,2^2,7^2)\), \(R=(1^2,2^2,14)\), and let \(H\) be the affine witness of 026. The complete projection of optimal means onto positive-weight rows is
\[
 h_P=5/6+d,\qquad h_R=H_R-d/7,\qquad 0\le d\le1/420.
\]
Every other positive-weight \(h\) is fixed at \(H\). Both rows have \(\mu=10\) and use the same price chord from \(t=25/3\) to \(117/14\).

**Longer lags.** Since \(W_R=7W_P\), replace both laws by \((\mathcal L_P+7\mathcal L_R)/8\). Their new common \(h=(5/6+7H_R)/8\) lies on the segment. Choose the zero-weight rows completing that point as below. This preserves the entire W-weighted mixture of stationary laws, so any collection of further pooled linear tests with these weights can be studied with **all positive-weight means fixed**. The replacement assumes the same observable on P and R.

**Why the exchange works.** Encode an increment by \(\sum_\lambda (\Delta h_\lambda/z_\lambda)x^\lambda\), where \(x^\lambda=\prod_{j\in\lambda}x_j\). Take
\[
 \frac{d\,x_1^2}{1568}
 \left[x_2^2(x_7^2-x_{14})-4x_2(x_7x_9-x_{16})
        +2(x_9^2+x_7x_{11}-2x_{18})\right].
\]
This changes just seven rows. The five auxiliary rows have zero weight. The marks read coefficients after substituting \(x_j=1+u_j\), up to the nonzero factor \(z_\alpha\) for mark \(\alpha\). Drop terms of weighted degree above 10. The bracket reduces to
\(2u_7(x_2-1)^2-4u_9(x_2-1)\), itself of degree 11 or higher. All marks survive. The seven box constraints hold at both endpoints of d at all four cap vertices.

**Why this is all.** At the interior prices of 028, a fixed mean determines the optimal triple of costs, affine on each catalogue chord. Minimize \(W(AF+BC_1+C_2)-(M^\top y)_\lambda h\) on each row with 026's mark prices. Of 626 composite lists, 82 positive-weight and 74 zero-weight rows have a whole minimizing interval. All others are fixed. Restrict the 139 marks and two tight pooled caps to these 156 variables. Rational elimination gives rank 141. Of the 156 rows, 51 have a nonzero coordinate in the kernel, just P and R with positive weight. Their kernel coordinates are in ratio \(1:-1/7\). A simultaneous inward move at the four cap vertices gives strict room on all 51 varying coordinates. Thus the optimal **mean vectors** have dimension 15, with 14 directions invisible to the weighted rows.

[Exact elimination and corner checks](../../../shared/tables/r36_motion.py) using [024's words](../../../shared/tables/r36_words.json), [026's data](../../../shared/tables/r36_lag_exact.json) and [row metrics](../../../shared/tables/r36_lag_lines.py).

tried-to-break: Keep only the P and R terms of the exchange. The mark (7) sees the first row and misses the second. The five zero-weight rows do real work.
