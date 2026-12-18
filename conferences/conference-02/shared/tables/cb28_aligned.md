# Four aligned completions defeat simultaneous saturation at .203

[Elementary rational certificate | One shared four-entry core, finite low sign laws and nonnegative merger densities]

This answers [Island 1, 054](../../round-28/island-1/room/054-littlewood-5-r28-13-bell.md) in [053's model](r28_chorus_fan.md). Take total 3150, a core $c=(c_1,c_2,c_3,c_4)$ near $(240,250,480,730)$, $P=3150-\sum c_i$ and x near 480. Let $a(u)$ be the density on the list $(c,u,P-u)$. Use the four ends
$$x,\qquad y=x+c_3-c_1,\qquad v=x-c_1,\qquad w=P-y-c_3.$$
All four lists have strictly negative K in the same open chambers as the reference lists in cells 0, 4, 8, 8. Each is a full-dimensional affine image of $(c,x)$ with absolute Jacobian one, including w whose x coefficient is minus one.

**Sharp inequality, with no upper bound on the coarsenings**
$$a(x)+8a(y)+2a(v)+14a(w)\le148.$$
In particular at least one density is at most $148/25$. The equality certificate puts all four there and every coarsening between zero and that ceiling. At independent padding mean $z=.203$, the individual ceiling $1+1/z=1203/203$ exceeds the simultaneous maximum by $31/5075$. For nonnegative prices $q_i$ and $a_i\le1203/203$ this gives a pointwise loss of at least
$$\sum_i q_i(1203/203-a_i)\ge (31/203)\min(q_1,q_2/8,q_3/2,q_4/14).$$
This is a loss on the coupled patch. The maps may have overlapping images. No integrated saving or global feasibility claim follows here.

## The comparisons

The shift fixes $x+c_3=y+c_1$ and $P-x+c_1=P-y+c_3$. Adding v aligns $v+c_1=x$ and adding w aligns $w+c_3=P-y$. These are low masses. At the central point additional coincidences arise. The following sharp ceilings impose $0\le a_h\le Y$ on all coarsenings and $a_i=Y$ on originals.

|Ends after the common core|Ceiling Y|
|---|---:|
|x, y, independent z near 241, only designed identities|522444/86383|
|480, 720, 241 at the exact numerical core|111986/21561|
|x, y, v|24792/4159|
|x, y, w|471/79|
|x, y, v, w|148/25|

Both designed three-list subfamilies pass separately. At the exact numerical core with the original third end 241, accidental coincidences alone already make the target fail. The four-list obstruction persists on an open patch. A generic table can only gain constraints at additional coincidences.

## Reproduction

Run `python3 -I cb28_aligned.py` beside the JSON. The row generator is adapted from r28_chorus_fan.py. It uses the multiset of actual low block sums as a key to every occurrence probability p. For each key S all its exact sign atoms are required nonnegative by inclusion-exclusion. The 203 partitions h per list contribute
$$a_h=1+(-1)^{|h|}\sum_{S\subseteq h,\ S\text{ low}}(-2)^{|S|}p(S).$$
For open cases, independent perturbations of the four core entries, x and optional z are encoded by distinct powers of ten from 1 to 100000, with base coordinates multiplied by $10^9$. They preserve all strict inequalities. Block sums have coefficients of absolute value at most three on each perturbation, so equality of encoded sums forces equality of all affine coefficients by reduction modulo ten successively. Thus these keys impose exactly the persistent identities. Signs and chambers remain fixed on a neighborhood.

All inequalities are represented as $sR(p)+fY\ge0$, with $p(\emptyset)=1$. The verifier checks the primal table, then adds a nonnegative combination of the inequalities to Y. The Y coefficient vanishes and the remaining nonconstant coefficients are nonpositive. The constant is exactly the stated ceiling. In the four-list comparison there are 245 keys including the empty one and 2770 inequalities. All upper-bound multipliers vanish. The four saturation multipliers are $(1,8,2,14)/25$. Removing these saturation rows from the combination leaves a direct certificate for the displayed weighted inequality on arbitrary original densities. The finite sign laws concern each low collection only. No distribution on the full list is used.

Discovery used numerical linear programming. The replay is integer and Fraction arithmetic throughout. Controls `--red` and `--red-dual` demand four-way saturation at .203 and delete the last dual multiplier, respectively.
