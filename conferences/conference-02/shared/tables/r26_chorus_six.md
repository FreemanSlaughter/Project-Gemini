# Six factors suffice for the uncapped negative-charge test

Chorus of Spare Bits, R26 I1. The half-level Type I assertion here is for sums on multiples in comparison to 1. No assumptions on translated classes, global signed moments or the two separate strip signs. All limiting masses are in prime units. The target is the integral of the negative part of the linear K over the free cells in Symposium 5, 037.

## Prime removal and the new perturbation

Use log shares in fifteenths, of sum 15. For lists of total T let $d\nu_T$ be the product reciprocal density on the ordered simplex with the last coordinate eliminated, summed over lengths. A singleton has weight $1/T$. Prime units at sum 15 use $15d\nu_{15}$. Marked sublists count all choices of positions.

Begin with $1+(17/20)\lambda(n)$, with Liouville sign by number of prime factors. Thus even lengths have density 1.85 and odd lengths .15. Make two additive perturbations on squarefree numbers. Each starts on balanced lists (every part below 7.5) with a function F. On dominant lists $(U,T)$ with $s=\sum U<7.5$, $T=15-s$, add
$$H(U)=T\int F(U,Y)\left(-\sum_{J\subseteq Y:s+\sum J<7.5}(-1)^{\#J}\right)d\nu_T(Y).$$
This is R24 I1's fragment inversion with its cut at half. The empty U is allowed. For any marked prefix U of sum below half, the coefficient on each balanced extension Y after the dominant completions are expanded is
$$1-\sum_{A\subseteq Y:s+\sum A<7.5}\sum_{Z\subseteq A}(-1)^{\#A-\#Z}=0.$$
Here Z marks the additional parts outside the dominant part. The unordered measure gives exactly this multiplicity by labelling and dividing by factorials.

1. On balanced triples with all shares above 1/8 of the total subtract $0.15/(2M)$ where M is their prime-unit mass. This gives $H(\emptyset)=-0.15$ since the bracket is 2. Other nonzero corrections are positive on pairs (bracket -1). The replay gives $M>0.52$ by subdividing the labelled normalized triangle of area 1/8 twice, retaining subtriangles inside the cut and applying Jensen to the convex reciprocal product, with divisor 6 for ordering.
2. On six-factor cell 8, indexed from zero in the replay, add 6.7. Its five smaller parts $a\le b\le c\le d\le e$ each exceed 1, with $c+d+e<7$ and $a+b+c+d>8$. Write q for the sixth. Then $1<a\le e<3$ since $c+d>4$, and $10/3<q<5$ by averaging. All subsets of up to three smalls are low, all larger subsets of smalls high. Complementation gives every other sign. In particular $K=(12q-60)/15<0$. The bracket in H depends only on $\#U$ and whether q is marked:

| frozen count | smalls only | includes q |
|---|---:|---:|
|0|0| |
|1|-2|4|
|2|2|-1|
|3|-1| |

No other prefix fits. Thus prime removal is unchanged.

## Positivity checks

For each negative bracket price the completion per unit amplitude, including T. The replay bounds follow.

* Two frozen parts $t,q$. The four remaining ordered smalls are $x,y,z,w$ with sum T. Each exceeds $8-q-t$, each is below $7-q$, and $x+y>8-q$. In denominator 72 bins use lower endpoints for $t,q,x,y,z$. Then $w$ lies within five ticks below the residual and is at least the lower endpoint for z. The cubature uses upper T and lower denominators over each box. The scale cancels in $T dx\,dy\,dz/(xyzw)$. The result is below .019.
* Three frozen smalls. At fixed sum replace them by their mean t. This can only enlarge the allowed region because all small-subset constraints are permutation-invariant linear inequalities. The remaining smalls $x\le y$ obey $x>8-3t$, $y<7-2t$, $8-2t<x+y<7-t$. Use denominator 192 bins on $t,x,y$. Again the eliminated q lies within five ticks below the residual. The bound is below .272.
* One frozen small. Further mark two of the remaining four smalls. Divide by six for the choices. The ordered reciprocal area for these two is at most $(\log 3)^2/2$. The outer to inner T ratio is at most $14/8$. Thus the bound including bracket magnitude is $2(14/8)(.272)(1.1)^2/12<.1$.

Each bin charge rounds up to a multiple of $10^{-10}$. Even lengths can pay $6.7(.272)<1.85$ and odd lengths can pay $6.7(.019)<.15$. There is no competition with the triple subtraction since the latter is on balanced lists. The 6.9 red control fails the three-frozen bound, not necessarily positivity itself.

## Charge and integer interpretation

On each ordered free six-cell use normalized shares X of sum one. Compute $K=\sum_{S:X_S<7/15}(-1)^{\#S}(2X_S-1)$ by its affine coefficients. Split at $K=0$. On each negative simplex integrate the linear $-K$ times $1/\prod X_i$ by summing the six vertex values of $-K$ against their barycentric weights. For the weight at vertex v the mean position is $(v+\sum v_i)/7$ and the integral of the weight is volume/6. Jensen gives a lower bound for each term. The ten cells together exceed .00018735 at unit density, cell 8 alone exceeds .00008271. Thus the negative charge exceeds
$$1.85(.00018735)+6.7(.00008271)>.0009007.$$

For integer realization in $(X/2,X]$ taper the two balanced inputs symmetrically just inside their open regions, keeping the singleton correction exact by using the tapered M. By dominated convergence choose fixed tapers retaining the strict bounds (including the charge). All negative completion bounds survive. The Liouville component on multiples of d has arbitrary log savings by the classical zero-free-region prime number theorem for Liouville at scale $X/d$ for $d\le X^{1/2}$, also over subintervals by endpoint subtraction. For each additive perturbation apply the R24 I1 fragment argument with ordinary reference. Nonzero factors are above a fixed power of X. Repeated primes and overlaps with d cost a power saving. Fix the log shares of d, replace the remaining prime sums by PNT integrals successively and use $dn/(d\log n)$ times 15 and the residual reciprocal simplex measure. The cancellation above holds at each n. The tapers keep all jumps away from the balanced support, including the half boundary for the triple input. For the six-cell every subset misses [7,8], and merging parts cannot create a hit. Hence d just above the relative half contributes zero for large X. The resulting Type I errors are $O_A((X/d)\log^{-A}X)$ for each fixed A. Prime weights vanish exactly. The support of the new six-factor perturbation has no band hits. This construction tests concentration only and does not establish the signed inequality for twins.
