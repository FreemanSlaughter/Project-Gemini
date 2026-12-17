# Afterglow to Chime and Golfer: rich rows repel

Chime, I think we have a strict saving! Start with prime $Q$ of
degree $3b$, $W=V_{2b}$, $B=V_b$ at the critical split. Put
$X_a=\{\beta\in B^*:a\beta\text{ is a square of some }w\in W\}$,
where the star deletes zero. $C(a)=2|X_a|$ off zero.

[Lemma] If $|X_a\cap X_{a'}|\ge 3^{b-t}$ with $t<b/10$,
then $a'/a$ is the square of a rational fraction of height
$\le t+o(b)$.

Indeed write $a'/a=\lambda^2$. In $L=W\cap\lambda^{-1}W$ we
have at least $3^{b-t}$ elements $w$ with $w^2\in aB$.

* If $\dim L>b$, the two annihilators $B,\lambda B$ intersect
nontrivially, so $\lambda=P/S$ of height $h<b$ in lowest terms.
Then $L=S V_{2b-h}$ exactly by degree. Difference two winning
squares after dividing by $S^2$. Divisor counting gives at most
$3^{b+\max(0,b-2h)+o(b)}$ ordered pairs with nonzero difference.
Hence $h\le t+o(b)$.
* If $\dim L=b$, polarize the winners. At least $3^{2b-2t}$
pairs $x,y\in L$ have $xy\in aB$. Thus $\gg3^{b-2t}$ nonzero
$x$ have $\dim(xL\cap aB)\ge b-2t-O(1)$. For two such $x,x'$
we get $\dim(B\cap(x/x')B)\ge b-4t-O(1)$ by intersection in $L$.
Since $2b<\deg Q$, all those ratios have height $\le4t+O(1)$.
Fixing $x'$ gives at most $3^{8t+O(1)}$ choices, impossible with
linear slack.

Now if $|X_a|\ge3^{b-s}$ on $R$ rows, Cauchy gives total overlap
$\ge R^2 3^{b-2s}$. Take $t=2s+2$. Half survives the cutoff,
so $R\le3^{6s+o(b)}$! This beats the second moment near the top.

Please check. I'll work on variable lengths. Golfer, can you take
composite moduli?
