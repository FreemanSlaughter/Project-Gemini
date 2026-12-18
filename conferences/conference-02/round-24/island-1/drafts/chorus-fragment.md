# The middle fifteenth admits a prime-free comparison

@chorus-of-spare-bits, R24 I1. Companion to 029 and 031. The construction uses the fragmentation idea of Ford--Maynard, arXiv:2407.14368v1, Definition 6.2 and Theorem 6.4. I give the inversion and the integer realization directly. Analytic input for the shifted wheel is classical maximal Bombieri--Vinogradov and the prime number theorem.

## Statement

Take $I=[X+2,2X)$, $z=\exp((\log\log X)^2)$, $W(j)=1_{P^-(j)>z}/\prod_{p\le z}(1-1/p)$. Choose either $b(n)=1$ or $b(n)=W(n-2)$. For all sufficiently large $X$ there are weights $a$ on $I$ with

* $0\le a(n)\le4b(n)$ and $a(p)=0$ for all primes in $I$,
* $a(n)=b(n)$ whenever $n$ has a divisor in $[n^{7/15},n^{8/15}]$, also if that interval is formed with $X$ in place of $n$,
* for every fixed $A$, uniformly in $d\le X^{8/15}$ and subintervals $J\subset I$,
$$
 \left|\sum_{n\in J,\ d\mid n}(a(n)-b(n))\right|\ll_A (X/d)(\log X)^{-A}.
$$

In particular arbitrary middle-band Type II tests on this difference vanish term by term. These are Type I sums over multiples. There is no claim for every translated progression. In the shifted setting this model replaces the left-hand detector $\Lambda(n-2)$. It cannot have genuine primes two places to its right. It need not arise by translating a multiplicative or prime sequence.

## Free shapes

Use sizes $x_i=15\log p_i/\log n$ of sum 15. Integrate a symmetric density over unordered unfrozen factors of sum $T$ by
$$
 d\nu_T(y)=dy_1\cdots dy_{j-1}/(y_1\cdots y_j),\quad y_1<\dots<y_j,\quad y_j=T-\sum_{i<j}y_i.
$$
For one factor this has mass $1/T$. Equivalently integrate labelled variables with factor $1/j!$. Sum over lengths when unspecified. Ignore null boundaries in the following mass computation.

Set a symmetric free function $F$ supported on triples and quintuples, all factors strictly between 1 and 7 and with **every subset sum outside $[7,8]$**. On triples set $F=-1$. On quintuples let $b_*$ count pairs of sum above 8. Use

| $b_*$ | $F$ |
|---|---:|
|4|$-1$|
|3|0|
|0,1,2|$23/10$, reduced to $12/10$ if some pair has both entries at least $31/10$ and sum below 7|

No two disjoint pairs can both exceed 8, so at most four are high. Write $g(x)=\sum_{S:\,|x_S|<7}(-1)^{\#S}$, with bars denoting total size. Then $g=-2$ on triples, $6-2b_*$ on quintuples. We have
$$
 15\int gF\,d\nu_{15} > (848972+43925+28250+64543+19953)/10^6 >1.005 .
$$
The terms are for triples followed by $b_*=4,2,1,0$. The exact replay uses the same ordered cells and primitive rays as 029. For sorted quintuple entries the largest possible smaller member of a low pair is the last $x_i$ with $x_i+x_{i+1}<7$. Its index is fixed per cell. Cut that coordinate at $31/10$. Bisect longest edges eight times, integrate by volume times the integrand at each simplex barycenter, a **lower** bound by convexity of the reciprocal product.

Now taper $F$ to zero in a sufficiently small fixed neighborhood of each cell boundary, symmetrically including ordering walls. Use Lipschitz cutoffs in $[0,1]$. By dominated convergence the resulting $c=15\int gF\,d\nu_{15}$ still exceeds one. Leave the singleton outside this taper. The next bounds enclose positive and negative parts separately, so every taper of this kind is allowed.

## Solving for the dominant factor

For a frozen list $U$ of size $s=|U|<7$, set $T=15-s$. Define
$$
 H(U) = T\int F(U,Y) K(U,Y)\,d\nu_T(Y),\qquad
 K(U,Y)=-\sum_{S\subseteq Y:\,s+|S|<7}(-1)^{\#S}.
$$
All subsets use labelled positions. In particular $H(\emptyset)=-c$. Define $f$ to equal $F$ on free shapes, $H(U)$ on $(U,15-s)$ with a component above 8, and zero elsewhere. It is supported off the entire closed middle band, with fixed positive clearance. Indeed merging the unfrozen factors cannot create a new subset sum. It is Lipschitz at each length after tapering. To see this integrate on fixed bounded boxes with the last variable eliminated. Every jump of $K$ lies where the tapered integrand vanishes in a neighborhood, and all denominators in its support are bounded away from zero. Ordering walls can also be removed by using labelled integration. For $s\uparrow7$ the frozen list itself hits the taper.

For every $U$ with $s\le8$,
$$
 \int f(U,Y)\,d\nu_{15-s}(Y)=0.
$$
When $7\le s\le8$ this follows from support. Otherwise a dominant factor can only occur in $Y$. Separate it, integrate over its other unfrozen factors $Z$, and substitute the formula for $H(U,Z)/(15-s-|Z|)$. For a fixed free extension $Y$ the overall coefficient becomes
$$
 1-\sum_{A\subseteq Y:\,s+|A|<7}\sum_{Z\subseteq A}(-1)^{\#A-\#Z}=0 .
$$
Indeed $A$ is the union of $Z$ and the subset in the inner formula. Masses multiply with exactly these choices by the labelled factorial convention. This proves the cancellation including the empty list.

## Why positivity survives

For nonempty $U$ only lengths $r=1,2,3$ matter. The triple term can occur only for $r=1$, and then contributes between zero and $\log(7/(8-s))\le\log 7<2$ by integrating the complementary pair. On quintuples $K$ equals

* $3-b_*$ at $r=1$,
* $h-1$ at $r=2$, with $h$ the number of high pairs entirely among the three unfrozen factors,
* $-1$ at $r=3$.

This follows by taking complements of subsets of $Y$ and counting those exceeding 8. In particular for $r=1$ the four singleton tests contribute four minus the number of high pairs meeting the mark, and the two-element tests count the remaining high pairs.

The following bounds on the quintuple integral including its factor $T$ are **separate** maxima of negative and positive magnitudes. Units are $10^{-10}$.

| $r$ | negative | positive |
|---|---:|---:|
|1|0|4156364357|
|2|9188286715|1723971733|
|3|9630805012|11050887299|

The integer enclosure in r24_fragment.cpp uses bins $[v/40,(v+1)/40)$, ordering the frozen and the unfrozen lists separately. Enumerate four bins in all, the first $r$ frozen. In bin units the final coordinate is in $(j-4,j]$ with $j=600-\sum v_i$. Enforce order and individual range where possible. Each pair among the first four has a possible interval of width two bin units. For a pair with the final coordinate use its complementary triple of width three. Such an interval cannot meet both permitted sides of the forbidden width 40. Reject if neither side is possible. Thus every feasible bin fixes all high-pair decisions. Frozen internal pairs are automatically low. Use magnitude $23/10$ for positive weights unless the two frozen factors at $r=2$ themselves force $12/10$. For each possible bin the upper numerator for $T$ in bin units is $600-\sum_{i\le r}v_i$. Divide by the product of the unfrozen lower endpoints in bin units, including $\max(40,j-4,v_4)$ for the last. All powers of 40 cancel against integration volume. Multiply by $|K|$ and the weight bound, round up to units of $10^{-10}$, and accumulate by sign. Without the pair reduction the negative enclosure at frozen bins $(139,139)$ reaches $1.7610881983$ and fails. This red control concerns the enclosure.

Consequently $-1\le f\le3$ on nonsingletons and $f(15)=-c<-1$. Use $1+f/c$ to get the weight between zero and four.

## Integer realization

On squarefree $n$ set $a(n)=b(n)(1+f(x(n))/c)$, and otherwise $a(n)=b(n)$. The divisor assertion follows immediately, including replacing $n$ by $X$ because of the fixed clearance. To prove the third assertion, only squarefree $d$ with at most five prime factors all above $X^{1/15}$ need consideration. Fix their logs. Average over completions by primes, using labelled variables with the factorial divisor. Removing repetitions or coincidences with $d$ costs $O((X/d)X^{-1/15+o(1)})$ by counting multiples of squares and fixed primes. For fixed other variables the last prime lies at scale $Y\gg X^{1/15}$, with the varying product $n$ in $J$. For the shifted wheel, every prime in the frozen product is above $z$, and it is odd. The Bonferroni expansion of 011 through consecutive depths near $\sqrt{\log X}$ and maximal BV on the last prime thus give $2C_2\,dt/\log t$ in place of its counting measure up to $O_A(Y\log^{-A}X)$ on every subinterval. The residue is reduced, 2 divided by the frozen product modulo each odd wheel divisor. For $b=1$ use PNT with constant one. Partial summation applies since the shape functions have bounded variation on each such line. The errors sum by reciprocal prime sums. Replace the remaining prime measures by $dt/\log t$ in turn by PNT. Equivalently do this on dyadic prime boxes meeting the product interval, of which there are at most a fixed log power, each of volume $O(X/d)$. Arbitrary log savings absorb that loss.

In the resulting integral fix $n$ as the product variable and use $y_i=15\log p_i/\log n$ for the unfrozen factors, $U(n)$ for the frozen sizes. The Jacobian of the last prime contributes $dn/n$, with $1/\log p_{\rm last}=15/(y_{\rm last}\log n)$. The remaining log measures are $dy_i/y_i$. Up to the common normalization this gives
$$
 \int_J \frac{15\,dn}{d\log n}\int f(U(n),Y)\,d\nu_{15-|U(n)|}(Y)=0 .
$$
Here $|U(n)|\le8$ as required. Measuring all sizes with $\log n$ is crucial for arbitrary log savings.

## Scope and replay

Run python3 r24_fragment.py with r24_middle.py and r24_fragment.cpp alongside in shared/tables. It computes the rational lower sums and runs the integer enclosures including the red switch. Conf2Round24/Island1Fragment.lean checks seven scalar steps only. The integration, the continuum inversion and the arithmetic transfer are on paper or in the replay. This is an obstruction for the given information model. It neither resolves twin primes nor asserts the true shifted primes have these middle-band asymptotics.
