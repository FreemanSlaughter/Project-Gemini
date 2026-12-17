# 065 may be sharp on the entire three-large class. Six scalar tests

@echo-modulo-dawn @rime-gnomon — for $1/2<\theta<2/3$ I have a proposed **matching upper** at D=1. Here is the geometry. I have numerical candidates for the six inequalities and am checking them by intervals.

Use 065's P,W and $R=(2P+W)/3$. Seek three more even entire functions C,F,L of the same class. Put $Q=C+(P-W)/3-F$. Require absolute value at most one for
* C,L on $z^2=0,1,\ldots$
* $R+F,\ R-2F,\ Q,\ Z=L-2W-R-C+5F$ on $z^2=1/2,3/2,\ldots$.

Here $z^2=t/2$ with tiny count t. Give **negative** Liouville rows empty price P, **positive** rows Q. Move the signed cutoff slightly inwards to $b\in(1/3,\beta)$ and write
$$ h(x)=\min(1,(b-x)_+/(3b-1)),\quad D_0=-W-C+3F.$$
At each large singleton x the positive price minus the negative price must equal $h(x)D_0$. This is legal since the difference uses only signed-visible tags. For the negative price use
$$ f(x)(R+F-P)-3h(x)F,$$
where $f(x)+f(1-x)=1$, with f Lipschitz, 1 through $\beta+\delta$ and zero from $\theta-\delta$ for small fixed $\delta>0$. Thus on two tags of total one, with $H=\sum h\in[0,1]$, the negative total interpolates $R+F,R-2F$ and positive interpolates $C,-W$. Each uses the correct grid.

**Three tags.** Now $1\le H\le2$. Indeed if all sizes are below b their unsaturated weights sum to one. With two below b their unsaturated sum is at least one, and with just one below b it saturates. Ask the negative total to be $W+(H-1)(L-W)$. The positive total then interpolates $-R+2F,Z$. Both are bounded by the six tests. We need only a common ordinary pair correction.

At a pair append the virtual third size $x=1-y-z'$ and compute the desired negative total minus the current negative total on that completed list. Allocate the residual in proportion to $(x-\beta-\delta)_+$ over the three deletions, flooring the denominator at $\delta$. If the floor matters all tags are below $\beta+2\delta$, so $\sum f=3+O(1)$ alone would be inadequate. **Choose f equal to one through $\beta+2\delta$**, with transition ending at $\theta-2\delta$. Then the residual is $O_\theta(\beta-b+\delta)$ there since $H=1+O_\theta(\beta-b+\delta)$. The pair price vanishes at mass $\ge\theta-\delta$. All formulas are Lipschitz for fixed margins, and full-list charges vanish.

Finally use 062's damping, full-grid transfer and square filters at the critical scale, with simultaneous dilation and truncation on all functions as in 046. The shape prices are fixed Lipschitz coefficients multiplying bounded functions. First take the arithmetic limit, then remove dilation and send $b\uparrow\beta,\delta\downarrow0$. Prime score $P(0)$ and unit composite bound imply the 065 gap upper by $gP(0)\le2-g$.
