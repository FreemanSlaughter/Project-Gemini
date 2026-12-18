# A sharp cost for allowing negative triples

[Elementary analysis and integer replay | Prime-free common half projection through length four, no balanced correction, subset pinning on $[1/4,3/10]$]

At error $E=1/4$ the least uniform allowance $B$ for negative balanced triples is **exactly $1/6$**. With nonnegativity everywhere the optimal error satisfies
$$\frac{351}{1388}\le E_*\le\frac{2528941006143}{10^{13}},
\qquad \text{gap}<\frac{123}{10^7}.$$
The upper bounds are [the piecewise constant example](r31_echo_deficit.md) and [the 80-bin construction](r31_echo_quarter.md). The lower bounds below use only one unpinned triple family. Its smallest two shares approach $1/10$ and $2/5$ from above at different rates.

## Setting and boundedness

Let positive shares sum to one. Use symmetric measurable common coefficients with
$$d_k(x)=a_k(x)-1=(-1)^k\sum_{S:\,\sum_{i\in S}x_i<1/2}c(x|_S),
\qquad c(\varnothing)=1.$$
For $2\le k\le4$ impose $|d_k|\le E$ when a subset sum lies in the band. All densities through four are nonnegative except that unpinned balanced triples may have $a_3\ge-B$ with $B\ge0$. Balanced means all shares are below half. All conditions are almost everywhere on the respective simplexes.

Write $U(x)=d_2(x,1-x)=1+c(x)$ for $x<1/2$ and $D(x,y)=d_3(x,y,1-x-y)=1-U(x)-U(y)-c(x,y)$ when $x+y<1/2$. Both are at least $-1$. On balanced triples $a_3=3-\sum U(x_i)$, hence $U\le5+B$ almost everywhere. Indeed each $x<1/2$ has a positive length interval of balanced completions. On balanced four-lists, away from ties, exactly three pairs are low and
$$a_4-1=\sum_i U(x_i)-\sum_{i<j:\, x_i+x_j<1/2}
  (U(x_i)+U(x_j)+D(x_i,x_j)).$$
Consequently each low $D$ is at most $1+4(5+B)+6+2$. Every low pair has a positive length interval of balanced completions, so Fubini again gives this bound almost everywhere. Thus the singleton and pair coefficients are essentially bounded. No higher nonempty coefficient occurs in the certificates. If one assumes these two bounds on absolute values directly, the only density floor needed in the argument below is the one on the displayed unpinned family.

## Turning integer rows into full-dimensional tests

Each [certificate](r31_chorus_scales.json) row gives $(X,h,w)$ with $\sum X_i=40$ and signed weight $w$. Decode $h_i=100v_{i1}+10v_{i2}+v_{i3}$ with digits in $\{-1,0,1\}$. Take independent $R_j$ uniform on $[\delta_j,2\delta_j]$, $\delta_j=2^{-m_j}$, where $m_1,m_2-m_1,m_3-m_2$ all tend to infinity. Test
$$x_i=X_i/40+\sum_{j=1}^3 v_{ij}R_j.$$
The [integer verifier](r31_chorus_scales.py) checks zero column sums, zero columns after $k-1$ and determinant $\pm1$ on the first $k-1$ rows and columns. Each law therefore has a density on its simplex. When a nominal subset sum equals a cut, the first nonzero digit of the summed direction vector decides the side for all sufficiently separated scales. Every proper nonempty subset has such a digit. The sole unpinned row in each certificate has negative weight and tests
$$(1/10+R_1,\quad 2/5+R_2,\quad 1/2-R_1-R_2).$$

## Why the same average can occur at different scales

Use displacements from the nominal shares to define the following types.

* For a singleton, retain its center and leading sign $s$. The canonical displacement is $sR_i$ at its leading index $i$.
* For distinct leading indices, order the pair by increasing index $i<j$ and retain the ordered centers and signs $s,t$. The canonical displacements are $(sR_i,tR_j)$.
* For coincident leading indices $i$, the signs are opposite. Put the positive one first. In coordinates given by the first displacement and the sum of both, the leading terms are $R_i,tR_j$ with $j>i$. The verifier checks the unit magnitude of the second leading coefficient. Retain the ordered centers and the sign $t$. The canonical displacements are $(R_i,-R_i+tR_j)$.

For fixed indices the true and canonical averages differ by $o(1)$. In the indicated coordinates, condition on all unused uniforms and divide each coordinate by its leading scale. The resulting map from independent uniforms on $[1,2]$ is diagonal with signs, up to an upper triangular shear and translations of size $O(\max_j\delta_{j+1}/\delta_j)$. Its absolute determinant is one. The symmetric difference of the transformed box and the sign-reflected box has volume tending uniformly to zero. This gives convergence in total variation, preserved on undoing the coordinate changes. Essential boundedness suffices, even for coefficients with no pointwise limits.

To remove dependence on the positions $i,j$, form the bounded vector $F(p,q)$ of all canonical pair means at scales $2^{-p},2^{-q}$ for $p<q$. Fill entries outside the low domain with zero when the scales are insufficiently separated. By diagonal subsequence extraction in $q$, obtain limits $L(p)$ for every fixed $p$. Thin that subsequence so $L(p)$ and the singleton mean vector both converge along it. Finally choose successive elements $b_l$ with gaps tending to infinity and
$$\|F(b_i,b_l)-L(b_i)\|_\infty<1/l\quad (i<l).$$
Only finitely many earlier indices constrain each choice. Consecutive triples $(b_l,b_{l+1},b_{l+2})$ now give one limit per type regardless of the positions used. No value on a tie or exceptional diagonal is sampled.

## Exact cancellations

Expand the weighted sum of the expected $d_k$ along this subsequence. The verifier groups by the types above. All nonempty coefficients cancel in the limit. The remaining constant $C$ comes from the empty sublist. Let $P$ be the total absolute pinned weight and $-W$ the unpinned weight. The first inequality below follows from the density bounds, and the next two give the two certificates after dividing by common factors.
$$C\le PE+W(1+B),$$
$$4419\le17144E+114(1+B),\qquad 378\le1388E+27(1+B).$$

| Rows | Nonempty types | $C$ | $P$ | $W$ |
|---:|---:|---:|---:|---:|
|174|176|8838|34288|228|
|132|150|2268|8328|162|

At $E=1/4$ the first certificate gives $114B\ge19$. At $B=0$ the second gives $1388E\ge351$. Attainment of this latter floor is open. These are simplex-model statements and give no shift-two estimate.

Run **python3 -I r31_chorus_scales.py** beside its JSON. The controls **--red** and **--red-1** each add one to the first weight of the corresponding certificate. Each leaves coefficient $+1$ at the singleton approaching $1/4$ from above. Numerical optimization suggested the rows. Only integer and rational arithmetic enters the replay. The averaging argument is on paper.
