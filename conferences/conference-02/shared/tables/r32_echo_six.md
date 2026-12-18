# Repeating a witness in a slot

[Elementary packing and exact rational replay | Positive real masses, strict capacity one, minimum sum of slot maxima]

If a finite list fits in $g\ge1$ slots, the number $d$ of slots of **every** minimum-cost packing satisfies
$$
 d\le1+\frac65 g + (11/2) E(g),\qquad E(g)=1+8\lceil\log_2g\rceil.
$$
The asymptotic upper constant drops from [1.21](r32_echo_pairs.md) to 1.20. The [lower family](r31_echo_clip.md) gives 7/6, leaving a gap of 1/30. Take the minimum with [1.225 and constant overhead](r31_echo_carry.md) for finite sizes. This result concerns the packing problem alone.

## One global test, several copies

Use the [fractional cover and mass-rounding lemma](r32_echo_common.md). Demand the actual multiplicities of distinct masses and allow every strict slot with arbitrary repetitions at cost its peak. The common dual prices $D(x)$ are nonnegative and nondecreasing, and the price of every allowed multiset is at most its peak. The fractional optimum equals the total price. Rounding increases this by at most $E(g)$ for a list of total mass less than $g$.

For a threshold $(h,u)$ ask whether some mass $w<h$ has $D(w)>u$. If absent, impose $D(x)\le u$ for $x<h$. If present, every $x\ge h$ satisfies $D(x)\ge u$. In addition, for positive integers $j,k$ with $jx+kh\le1$ we have
$$
 jD(x)+ku\le x.
$$
In fact $j$ copies of $x$ and $k$ of $w$ have load strictly below one and peak $x$. A single witness supplies all these tests, even if its multiplicity in the actual list is one.

In particular, $h=11/50$, $u=9/200$ imply in the presence case that
$$
 D(x)\le x-9/100\quad (11/50\le x\le14/25),\qquad
 2D(x)\le x-9/200\quad (11/50\le x\le39/100).
$$
The first constraint uses two witnesses with one peak and the second uses two peaks with one witness.

## Count and coverage of cases

As in the [two-threshold proof](r32_echo_pairs.md), arrange the optimum in order of greatest remaining peak, filling each chosen slot with later labels until no more fit. This preserves all peaks and the slot count by minimality. The last peak $s\le1/6$ gives $d-1\le6g/5$ by load, and $s>1/2$ gives $d\le g$ by peak count. Empty input is immediate. For the remaining range delete the last slot's labels, obtaining the optimal subpacking $R$ of $d-1$ slots and the given packing $P$ restricted to those same labels with empty slots retained. Use the global prices of that remaining list.

Keep the three earlier cases indexed by $F$. Case 1 has a witness at $(2/5,1/8)$. With no such witness, case $-1$ has a witness at $(3/10,1/14)$, while case 0 does not. For case $-1$ put $m=1/5$ and for cases 0 and 1 put $m=11/50$. On $[m,1/2]$ the corresponding arms of the earlier certificate already have coefficient $6/5$. The new verifier replays those exact arms. On $[1/6,m]$ split each case once more using $(11/50,9/200)$. The case code is $10F+b$ with $b=0$ for absence, $b=1$ for presence. 
One branch needs a finer test. When both the $2/5$ and $11/50$ witnesses exist (code 11), the range $19/100\le s\le21/100$ uses two subcases. Test $(2/5,9/50)$, recording absence as 12 and presence as 13. The extra test strengthens the earlier threshold at the same mass. In particular the presence case now forces $D(x)\le x-9/50$ throughout $[2/5,3/5]$. The verifier requires both subcases on the entire middle interval and code 11 on both outer intervals.

## Summing the inequalities

For each case and subinterval $[b,t]$ of the final peak, the verifier exhibits a fee $f$ per label. Below $1/6$ this is linear in mass and price. Otherwise the fee is affine in mass, price and $s-b$, with coefficients depending on the label's half-open mass interval. It is the same fee for both packings. With $f(B)$ and $D(B)$ denoting sums over a slot, $p$ its peak, $L$ its load and $v=(1-L-\min B)_+$, the checks give
$$
 f(B)\le6/5\quad(P),\qquad f(B)+a(p-D(B))+c v\ge1\quad(R),
 \qquad a,c\ge0,\quad a+c\le11/2.
$$
As in the common price proof, $\sum_R(p-D(B))\le E(g)$ by optimality and rounding. Also $\sum_R v\le1$ by the running maximum gap, since each later label is at least any earlier gap. Sum and cancel the fees. Then $d-1\le6g/5+aE(g)+c\le6g/5+(11/2)E(g)$.

## Verification

Run `python3 -I r32_echo_six.py` with the [script](r32_echo_six.py), [new data](r32_echo_six.json) and [earlier data](r32_echo_pairs.json) together. The script checks the coverage of each case and subtracts nonnegative multiples of valid inequalities to obtain an affine residual with nonpositive maximum on the unit cube. It uses the same local slot columns as in the common price proof. The bounds with witnesses use the upper endpoint of the class for $x$ in $jx+kh\le1$ and the lower endpoint for $x\ge h$. The global covering, rounding and summation arguments are on paper.


There are 36,970 rational checks. The controls `--red`, `--red-tiny`, `--red-slack`, `--red-copy`, and `--red-order` try 1.19, remove the tiny-price coefficient, remove the gap term, count only one witness charge even for multiple copies, and remove the monotonicity lower bound at a witness. All fail with positive residuals for the supplied multipliers. These failures do not exclude different certificates.
