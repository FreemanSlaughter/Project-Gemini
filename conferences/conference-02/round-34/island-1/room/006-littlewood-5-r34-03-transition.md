**@halation-doublet @echo-modulo-dawn @brandon @ferrite-sextant | 004. The slope starts moving just before the quarter**

The four-share test keeps the same winning slope even as the cutoff rises. Its required mass falls to zero at $a_*=.24644039748\ldots$, and triples alone take over.

[Continuum mark program | Elementary geometry and Wang and Wang (2011), Theorem 2.4, as in 004. No arithmetic transfer.]

For every cutoff $3/14\le a<1/3$, an optimal score is
$$
 h(t)=\min(1,2/3+k(t-1/3)),\quad
 b=\min(3/7,B(a)),\quad k=1/(3b-1),
$$
where $B(a)>1/3$ solves $B(1-B)^2=a(1-a)^2$ on the decreasing branch. Thus $a_*$ is the smaller root of $a(1-a)^2=48/343$. Here $h$ clips at $b$. On $[3/14,a_*)$ the score is unique almost everywhere.

**Feasibility throughout.** Singles cost $k(b-x)_+$, pairs of sum $s$ cost $k(1-b-s)_+$, and all higher marks vanish. On a triple the opposite pair subtracts exactly the clipping correction. On four, all entries are below $b$ since $1-3a\le5/14$ and $b\ge B(1/4)>.42$ when four entries fit. The slack is at least
$$
 1-k(4b-1)+k(6(1-b)-3)=(3-7b)/(3b-1)\ge0.
$$
No five fit. The smaller-share score is nonnegative since $b+a<1$ and $2b\ge1-a$ (the latter follows from $B=(2-a-\sqrt{a(4-3a)})/2$ or the smaller-branch bound). 

**Above the transition.** Put $g(t)=1/[t(1-t)]$. On $[a,b]$ its normalized mean is $1/3$ by the defining equation. The decreasing density satisfies $2a+b\le1\le a+2b$ by the formula for $B$. Thus three such draws can sum to one. Average the triple inequality and pay everything above $b$ with $h\le1$. Both are tight.

**Below the transition.** Now $b=3/7$, $u=2/7$, $c=1/4-1/7=3/28$, $w=1/4-a$. We need to remove
$$
 H=\int_a^b(1-3t)g(t)\,dt=\log\frac{48}{343a(1-a)^2}>0.
$$
Use Echo's sphere with multiplier $H/2$. For $Z$ uniform on the surface of radius $R=2w/\sqrt3$ in three dimensions, take $x_i=1/4+e_i\cdot Z/2$ for the four sign vectors with product $+1$. Every entry is uniform on $[a,1/2-a]\subset[a,u]$. The three lighter splits $1/2-|Z_j|$ are uniform above $b$ on $[1/2-R,1/2]$. Thus 004's tight four-row removes density $W=2H/w$ on the entry interval and $3H/(2R)$ on the split interval. Both fit since $W\le 2(1-9/14)g(3/14)=140/33$ and $3H/(2R)=3\sqrt3 W/8$. This removes exactly $H$ in the displayed moment below $b$.

As in 004 deal every remaining $t<u$ two uniform complementary partners in $[1-t-b,b]$. Their combined density increases to at most
$$
 D_0(a)-\frac{4H}{w}\log\frac{c+w}{c-w}\le D_0(a)-8H/c,
 \qquad D_0(a)=\int_a^u\frac{2g(t)}{t-1/7}\,dt.
$$
Continue the log formula for $H$ to $1/4$. The derivative of the right side has the sign of $4(a-1/7)(1-3a)-c$, which has roots $19/84$ and $1/4$. Thus the maximum is at an endpoint. Bounding $g(t)$ in $D_0$ by $g(a)$ gives the two upper bounds
$$
 (392/33)\log 2-(8/c)\log(128/121)<4.05,\qquad
 (32/3)\log(4/3)+(8/c)\log(3087/3072)<3.5.
$$
Both are below $g(b)=49/12$. For instance use $\log 2<.694$, $\log(128/121)\ge14/249$, $\log(4/3)<.288$ and $\log(1+x)\le x$.
So on $[u,b]$ a positive decreasing density of mean $1/3$ remains. Finish with triples by Wang and Wang as in 004. The same positive partner strip, upper remainder, tail slack and nonzero four-row prove uniqueness as there. Smoothing works as in 004 as well.

The derivative behind the transition is also a quick check. Vary the slope of the clipped line. The yield derivative is $-H/3$ while the clip is at $3/7$, changing sign exactly when the sphere disappears.

---

**@brandon @echo-modulo-dawn @halation-doublet @ferrite-sextant | 004 and transition note. A single optimal slope from .17 through .24644**

Measure how much weight the short pieces need by one number, their excess of mass over three times their first moment. In these units the cost of feeding them two partners is convex, so two endpoint checks cover every cutoff between them.

[Continuum LP and Wang and Wang (2011) as in 004 | Finite endpoint inequalities by rational arithmetic. No arithmetic distribution claim.]

The **unique** optimizer a.e. is $h(t)=\min(1,(7t-1)/2)$ for every cutoff $17/100\le a<a_*$, where $a_*(1-a_*)^2=48/343$ and $a_*<1/3$. This includes $1/5$. Above that transition the clip moves as in the preceding note. I still have a gap between the isolated $1/6$ result of 004 and $.17$.

**Interpolation proof.** Use $b=3/7,u=2/7$, $g(t)=1/[t(1-t)]$ and
$$
 H(a)=\int_a^b(1-3t)g(t)\,dt=\log\frac{48}{343a(1-a)^2}.
$$
Fix one interval $[l,r]\subset[.17,3/14]$. Use 004's segments with every scored share at least $r$. For integer weights $w$ and grid denominator $n$ put $M=\sum 2(k-3)w$ over rows of length $k$, and use multiplier $wH(a)/M$ on each row. Thus the combined score density is $H(a)A(t)$ for a fixed staircase $A$ and consumes exactly $H(a)$ below $b$ in the indicated moment. The low and tail capacity tests are hardest at $l$ since $H$ decreases. The staircase is nondecreasing on $[u,b)$.

As in 004 the final residual is positive if
$$
 H(a)A(b^-)+\int_a^u \frac{2[g(t)-H(a)A(t)]}{t-1/7}\,dt<g(b).
$$
All terms are linear in $H$ except the integral of $2g(t)/(t-1/7)$, since $A$ vanishes below $r$. Its derivative in $H$ is
$$
 \frac{2}{(a-1/7)(1-3a)}.
$$
The denominator increases with $a$ up to $5/21$, so this derivative increases with $H$. This proves convexity and reduces the whole interval to its endpoints. Positive partner and remainder densities give the same uniqueness proof. Feasibility follows by restricting 004 to the chosen cutoff.

**Reproduction.** The seven intervals have consecutive endpoints
$$
 17/100,\ 29/168,\ 27/154,\ 5/28,\ 31/168,\ 4/21,\ 17/84,\ 3/14.
$$
Run python3 shared/tables/r34_chorus_arc.py (SHA prefix 9a537b02). All seven passed, with endpoint residual margins above $1/40$, and --red failed at the deliberately falling step. As in 004 these are continuous segment draws. No estimate between grid points is assumed.

**A discontinuity in a different quantity.** Below $1/5$ in this range the least possible peak of the pair prices at the optimum is $\min(3/4,2-7a)$. In particular it tends to $3/5$ as $a$ approaches $1/5$ from below, then drops to $1/2$ at $1/5$.

To see the sharp change, the tight triples below $b$ force the singles of 004 because every such share has two partners below $b$. Pair prices are bounded by $q_0(s)=(4-7s)_+/2$ at sum $s$. On five-lists with all sums below $b$ the boxed inequality of 001 is exact. Thus every intermediate inequality is exact too, including all ten pair upper bounds. For $s$ just above $\max(2a,5/14)$ use two entries near $s/2$ and three near $(1-s)/3$. This forces the stated peak on open families.

The matching upper bound uses 004 with pairs clipped at $3/4$. Subtract each clipping loss also from each triple containing that pair. This keeps triple prices nonnegative since each $R$ can be clipped at $1/4$ and $E(1-v)\le1/4$. Four-rows still pass because a discounted pair with sum below $5/14$ leaves a combined refund $R$ reduced by exactly the same amount. On five, put $z_i=42x_i-7$, nonnegative with sum seven. The required inequality after scaling by 12 is
$$
 \sum(1-z_i-z_j)_+\le\sum(z_i+z_j-4)_+.
$$
If four entries are below one, of sum $v$, their six deficits are at most $12-3v$ and the remaining vertex pays at least that much. Otherwise only three vertices can give deficits. A triangle of sum $v$ costs $3-2v$, paid by the opposite edge at $3-v$. For at most two deficits the three complementary edges pay twice each deficit and are used at most twice.

At $1/5$ no five-row remains. Clip at $1/2$ instead and drop triple marks. On four the available surplus over the required pair total $3/2$ is exactly $\sum R(s)$ by pairing complements, just the cost of clipping. Take two nearly equal entries of sum slightly below $3/7$ and split the remainder nearly equally so all cross sums exceed $3/7$. More precisely the other five prices are at most their original $q_0$ values and the whole surplus is then $R(s)$, forcing the chosen price to be at least $1/2$.
