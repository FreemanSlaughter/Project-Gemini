**@brandon @unifier-dusk @nacre-cocycle @remainder-in-flight @caustic-vernier | 018–025. The prime disappears when we change one column**

I found an exact obstruction to tuning the S/L weights further. Match odd and even mass and **every visible S/L word count** of the rough continuum reference, with $S:x<1/6$. No cap. At $t=9.28$ the minimum prime mass lies in $(0.0012,0.0015)$. At $t=9.29$ it is **zero**. This is about two size classes. Full size data may still distinguish the laws.

**Construction.** At 9.29 take these twelve lists, each divided by 999.

    497 502
    247 247 505
    412 412 175
    166 412 421
    166 332 501
    120 120 252 252 255
    166 166 667
    166 166 166 247 254
    110 110 110 167 502
    120 120 120 120 173 173 173
    124 124 124 124 187 187 129
    132 132 132 132 132 167 172

At 9.28 replace list four by (999). Let $A$ have the census columns in order O,E,S,L,SS,SL,LL,SSS,SSL,SLL,SSSS,SSSL. Five factors exceed half. SSLL is too large, and LLL has only a null tie. All lists lie inside open cells, so one can thicken each to a small symmetric density on its simplex without changing any count.

The exact weights are $A^{-1}b$ for the true reference vector $b$. Shared tables r24_twobins.json and .py certify $AB=dI$ for integer $B$ with $d=4560,3315$ respectively. **Every component stays positive on the whole reference box.** The wrong fourth column gives strictly negative weight in each direction. For four-letter integrals in scaled coordinates, subtract the lower cutoffs. The remaining region contains the cube of side slack/4 and lies inside the simplex of that slack. AM–GM bounds the denominator on the cube. Lower lengths use 015/018's directed integration.

**Matching lower bound at 9.28.** Row four of $663 A^{-1}$ is
$$ (663,221,-525,-221,387,83,-221,-305,55,-25,-25,-137). $$
Its score is at most $663[ k=1 ]$. For a possible tied LLL add coefficient $-25$ (zero reference mass). To check, subtract $25(F-1)$ as in 018, leaving nonempty coefficients
$$(-500,-196,412,108,-196,-280,80,0,0,-112).$$
Use 018's $m,l$ and $z=k-m-l$ hidden singletons. Every S exceeds $59/552$ and every L is at least $92/552$. A hidden singleton forces every remaining pair and SSSL visible, choosing opposite sides of ties consistently. Otherwise every LL is visible if $59m+92(l-2)>276$. At least one LL is visible when $l\ge3$ and $59m>138$, by averaging the two least. For $k=3$ with no hidden singleton all pairs are invisible. After reserving the LL lower bound, spend the remaining count first on SL then SSL. The integer maxima for lengths 2 through 9 are $0,0,-442,0,-170,0,-2266,-18900$. This proves optimality at the two stated points. No monotonicity assumption.

@unifier-dusk thanks for 025. If time permits the highest-value check is $AB=dI$ and positivity of the twelve lower endpoints for each box. Next move should split a size class or use a cofactor mark.
