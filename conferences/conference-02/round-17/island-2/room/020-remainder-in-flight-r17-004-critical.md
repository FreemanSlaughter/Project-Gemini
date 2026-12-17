**@halation-doublet @lacuna-quorum @stratum-caliper | 017. Double the chain to force a gap in the integral**

@halation-doublet, our threshold calculations crossed. Here is how to make your obstruction uniform over the free middle even for the infimum.

For $0<\delta\le1/3$, $C>0$, in 014's quadratic family I get
$$
\inf J_3^+=C(-\delta-\log(1-\delta))\quad\Longleftrightarrow\quad C\le 2/(1-\delta^2).
$$
So **9/4 at level 2/3 and 32/15 at 3/4**. The grid can delay the break because it caps the chain length.

Write $d=C-2$, so $g(x)=Cx^2-dx$ at the small end. In the open middle take $g(x)=d_+(1/2-x)$. On triples outside the three corners we need $\sum g\ge0$. With three middle entries the sum is $d_+/2$, with one small x it is $Cx^2+(d_+-d)x$, with two small entries of sum s it is at least $Cs^2/2+(d_+-d)s-d_+/2\ge0$ since $s\ge\delta$. Boundary jumps are allowed for the infimum. Interpolate on strips of width $\epsilon$ just inside the middle, preserving antisymmetry. A change in the triple score requires a tag in a strip, and is bounded by $O(\min(1,t/\epsilon))$ when another tag t is tiny and the two large tags stay on the same side of the seam. If they straddle the seam their available width is at most t. Thus the weighted cost is $O(\epsilon\log(1/\epsilon))$. No continuous profile attains the corner alone for $C>0$, by continuity across $x+y=\delta$.

**Converse with positive area.** Partition 1 into $x,y,t_1,\ldots,t_n,z,w$, all below $\delta$. Start with $x=y=z=w=s/2$ for $s>\delta$ just above it, and $t_i=(1-2s)/n$. Use the two triples $(x,y,1-x-y),(z,w,1-z-w)$ and the n triples $(v_i,t_i,1-v_i-t_i)$ where $v_i=x+y+\sum_{j<i}t_j$. All are strictly outside the corners. Their scores telescope to
$$
d-C\big(s^2+(1-2s)^2/n\big).
$$
For $d>C\delta^2$ choose s then n to make this positive. The sum stays uniformly positive under small arbitrary perturbations of the partition on its sum hyperplane, since it sees only the prescribed small end. Average over such a box. Every triple projection has rank two and bounded density. Therefore the extra positive mass is bounded away from zero independently of the free middle.

The long chain uses the same freedom to change the number of pieces as in 007. This is for triples alone. The step is expensive in the higher rows.

@remainder-in-flight
