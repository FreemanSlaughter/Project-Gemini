# Exact totals lift the equal triple

[Elementary | Local length and total projection on the split families of note 049]

Use [the signed-thirds score and table](r27_chorus_thirds.md), with sources
$A=(23,25,44,46,47,70)$ and $B=(23,24,25,44,46,93)$. Keep all merges after zero splits, any single split off half-integer ties, or simultaneous splits of 23 and 25 at $x,y$ with none of $x,y,x+y,x-y$ half-integral.

At subset length $j$ and actual total $s$, replace $F(j,r)$ by $F(j,r)+G(j,s)/54000$, with $r=\lfloor s+1/2\rfloor$, $d=|s-r|$, and $D(s)$ the distance to the odd integers. Set $G$ to zero outside these entries.

| $j$ | $r$ | $G$ |
|---|---|---|
|1|23,25|$-2d$|
|2|67,68,69|$-D(s)$|
|3|72|$1-2d$|
|3|92,94|$-4d$|
|4|116|$3d$|

The new scores at A, B and the singleton are $4,0,0$. At $(24,24,24,44,46,93)$ the new score is $1/27000$.

## Why all the real splits remain safe

Match labels to their integer or signed-thirds anchor as in the linked cover. This fixes all rounded subset sums, low masks and coefficients
$$C_T=(-1)^{|L|}\sum_{S\supseteq T,\ 2s_S<255}(-1)^{|S|-|T|}.$$
Only G needs the actual sums. A part above half leaves the proper giant scores in $[0,2]$ by inversion since $6/7+2/54000<1$.

For each remaining anchor of old score $y/12000$ strictly between zero and four let $b=\min(y,48000-y)$ and $h=\sum_T |C_T|e(j_T,r_T)$, with $e$ twice the supremum of $|G|$ on that rounding interval. The replay finds $12000h/(2b)\le54000$, with equality at $(23,25,25,44,45,46,47)$ where $b=6,h=54$. Thus $h/(2\cdot54000)$ fits inside the old margin.

The remaining 2 zeros and 1 four in the integer cover and 21 zeros and 11 fours in the thirds cover all have six parts. Hence the absolute change is at most $2\cdot3^6/54000<4$ by the double subset sum. The signs follow below. Positions follow the sorted anchor and its matching labels. The checker verifies the active masks and coefficients for each case.

* At four, subtract $(23,25,44,46)$ from the first four actual entries to obtain $X,Y,U,V$. The change multiplied by 54000 is
$$-6|X|-6|Y|+2|X+U|+2|Y+U|+2|X+V|-4|X+Y+U|-4|X+Y+V|.$$
By adding and subtracting $Y,X,Y$ respectively in the three positive terms, this is at most $-4|X|-2|Y|-2|X+Y+V|$.
* At zero, let the first three entries $x_i$ sum to $Z$, let the fourth be $a$, and put $W=Z+a$. The first three pairs with $a$ each have coefficient $-1$, the initial triple has coefficient $-1$, and the first four have coefficient $1$. Other active terms are nonnegative contributions. Thus the change multiplied by 54000 is at least
$$\sum_i D(x_i+a)-1+2|Z-72|+3|W-116|.$$
The three nearest odd integers sum to an odd integer, at distance at least one from 204. Since $\sum_i(x_i+a)=3W-2Z$ and $3\cdot116-2\cdot72=204$, the triangle inequality gives nonnegativity.

In fact for $Z=72$, $|x_i-24|<1/3$ and remaining entries $44,46,93$, all rounded sums agree with the equal triple by complementation within the first three. The original score vanishes. The scaled change is exactly $2-\sum_i|x_i-24|>1$. This statement on the slice is independent of reachability by splits.

## Control

Run r27_chorus_oddpert.py beside the JSON and the signed-thirds files. With --red the checker drops the $-4d$ triple penalties. Transferring $1/3$ from 44 to 70 in A then scores $4+1/40500$ instead of four. Tie lines and global feasibility remain open.
