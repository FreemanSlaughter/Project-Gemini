# Sharp pinning at the band [1/4,3/10] with nonnegative pairs and balanced triples

[Elementary | Common half projection on pairs and balanced triples, no balanced correction]

Use [the balanced identity](r30_chorus_pin.md) with zero prime mass. Change variables to $t=20x-5$ so the band is $(0,1)$ up to null endpoints. Let $v(t)$ be the pair density at $(x,1-x)$ minus one. For $t_i\in(-5,5)$ of sum five the balanced triple density is
$$a_3=3-\sum_i v(t_i).$$
Assume $v\ge -1$ and $a_3\ge0$ almost everywhere. On the band require $|v|\le e$. On any balanced triple with a band entry require $|a_3-1|\le r$. Then
$$2\le 5e+8r.$$
In particular the smallest common bound on these two errors is $2/13$.

## Positivity

For almost every $t\in(5/2,5)$ one has $v(t)\le2$. Indeed if a positive-measure subset has $v>2$, draw two points in it. Their completion is in $(-5,0)$, with deviation at least $-1$. The sum exceeds three on a positive-measure set, a contradiction. Now two band entries complete into $(3,5)$. Thus almost every pair of band entries has deviation sum at least $-r$. Taking both from a putative positive-measure set of values below $-r/2$ shows $v\ge-r/2$ almost everywhere on the band.

## Seven rows

For $0<a<b<1$ put $r_1=b$. Split $b-a$ into the seven positive quantities
$$p_1,p_2,1-q_1,1-q_2,1-s_1,1-r_2,1-s_2.$$
With $i=1,2$ use the root and the two branches
$$+(a,B_1,B_2),\qquad -(q_i,B_i,C_i),\qquad +(p_i,C_i,D_i),\qquad -(r_i,s_i,D_i).$$
Complete each branch backwards to sum five. Thus $D_i=5-r_i-s_i$, $C_i=r_i+s_i-p_i$, $B_i=5-q_i-C_i$. The split gives $3<D_i<4$, $1<C_i<2$, $2<B_i<3$ and $B_1+B_2=5-a$. For example $(1-q_1)+(1-r_1)+(1-s_1)+p_1<1-a$ by construction. All rows hit the band.

The nine band labels have just the affine constraint
$\sum_i(q_i+r_i+s_i-p_i)-a=5$. Each row projects with rank two on its triple plane. For the leaves use $r_i,s_i$, for intermediate rows use $p_i,r_i+s_i$ and $q_i,r_i+s_i-p_i$, and for the root use $a,B_1$. A variable in the opposite branch absorbs the constraint. Hence preimages of all exceptional sets are null, and Fubini on the split gives the following bound for almost every ordered pair $a<b$.

Negate the indicated signed sum so its net row count is one. Every internal deviation cancels. Five positive band terms cost at most $5e$, the two terms $-v(p_i)$ cost at most $r$ in total, and the seven triple errors cost $7r$. This leaves
$$2\le 5e+8r+v(b)-v(a).$$
Sum over adjacent entries of a generic increasing sequence of $N+1$ band points. The difference of the two extreme values costs at most $2e$. Divide by $N$ and let $N$ grow.

If positivity away from the tested rows is dropped, use $-v(p_i)\le e$ instead to get $2\le7e+7r$. The tested-row example $v(t)=(2t+2\lfloor t\rfloor-1)/7$ attains equal errors $1/7$ since the three floors sum to three or four. That example violates global nonnegativity.

## Attainment with positivity

Let $j=\lfloor 2t\rfloor$. Use $13v=-13$ for $j<-2$, and for $j=-2,-1,\ldots,9$ respectively take
$$13v=(-4,-1,-1,2,6,9,13,16,20,23,26,26).$$
The indices of a balanced triple sum to eight or nine off the bin boundaries. The [integer replay](cb30_telescope.py) checks all 77 sorted index triples, including 21 with a band hit. They give $a_3\ge0$ everywhere tested and $|a_3-1|\le2/13$ on the hit cells. The pair checks are immediate. This establishes sharpness for pairs and balanced triples only. Higher lengths and the fixed-shift arithmetic problem remain open.

Run python3 -I cb30_telescope.py next to [the table](cb30_telescope.json). The --red control attempts the former $1/7$ threshold against the new necessary inequality.
