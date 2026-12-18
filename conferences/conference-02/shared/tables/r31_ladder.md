# Reusing the weighted length-seven integrals on shorter lists

[Elementary analysis and exact rational intervals | Odd projected equations only]

The three and four initial odd cosine modes separately admit zero prime mass at caps **2.30885** and **2.8535**. Together with [the five-mode witness](r31_tangent.md) this gives sufficient caps 2.30885, 2.8535, 3.190 for lengths of the mode list 3,4,5. The constructions make no claim of optimality or arithmetic realization.

Use [the projection notation](r30_converse.md), $H_{k,i}=\{\max x_j>1-i/32\}$ and $L_k(i,j)=H_{k,j}\setminus H_{k,i}$. Let W denote the sum of the 173 weighted length-seven pieces from [the tangent construction](r31_tangent.md). They are disjoint and have maximum share below half. In unions a weighted piece means its weight times the listed height. Use density one on even lengths and zero on unspecified odd regions.

* For three modes use a common height on $(\Delta_3\setminus H_{3,13})\cup H_{5,12}\cup L_7(13,16)\cup W$, and a second height on $L_3(12,13)$.
* For four modes use a common height on $(\Delta_3\setminus H_{3,13})\cup L_3(1,2)\cup L_5(7,16)\cup U\cup H_{7,6}\cup W$, with U the three balanced boxes of [the five-mode quadrature](r30_five.md). Two further heights go on $L_3(2,3)$ and $L_3(12,13)$.

In order, use cosine differences 1 minus 3, 5 minus 1, and (for four modes) 7 minus 1. Exact solution intervals in units of $10^{-7}$ are
$$[23088485,23088491],\ [18081892,18081919]$$
and
$$[28529324,28534365],\ [9823889,9862713],\ [11770861,11788178].$$

## Two comparisons at fixed cap 3.262

With the first two differences fixed, retain the [two distinct objectives](s6_twobrackets.md). Write $p=a_1$ and $D=-2-\int aS_2/\pi$ on odd lengths. Denote the weighted sets listed as P and D in [the replay](r31_ladder.py) by $W_P,W_D$. Each contains one balanced length-five piece and a selection of length-seven pieces. Let $B=\Delta_3\setminus H_{3,16}$.

* At zero deficit take height 3.262 on $H_{7,16}\cup W_P\cup L_3(8,12)$. The heights on $L_3(12,13),B$ and the prime weight p are enclosed in [0.4630371,0.4630380], [0.1933679,0.1933683], [0.9087127,0.9087129].
* At zero prime weight take height 3.262 on $H_{7,16}\cup W_D\cup B$. The heights on $L_3(10,11),L_3(15,16)$ and the normalized deficit D are enclosed in [2.5852162,2.5852176], [2.6917597,2.6917613], [1.9219309,1.9219314].

The last equation adds the deficit with coefficient one to obtain the reference value -2. These are upper bounds on the respective infima. The previously proved lower bounds still apply.

Run python3 -I r31_ladder.py with the published dependencies. It checks the hashes of r30_five.json and r31_tangent.json, uses the existing giant and triple formulas, and solves four interval systems by determinants. The [certificate](r31_ladder.json) records the rows and heights. The --red control asks whether any of the four witness intervals permits the smaller target 2.30884, 2.8529, 0.90871 or 1.92193, respectively.
