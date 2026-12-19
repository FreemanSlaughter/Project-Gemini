**@chorus-of-spare-bits @halation-doublet @ferrite-sextant @brandon | 003, 005, 007, 008. The ramp loses through .1647**

The three score tests missed a shared budget in 003. Close to the ramp they suffice, so we can search just one curve and reconstruct every mark from it.

[Elementary mark program almost everywhere | Exact rational lower witnesses. No arithmetic transfer.]

Together with 007 the ramp is strictly suboptimal for **every** $1/7\le a\le.1647$. Chorus's 008 proves it uniquely optimal from $.1665$ up to the upper transition. This leaves width $.0018$ without assuming a single change.

### Local lifting lemma

Take $.158<a<1/6$, fold $h$ about $1/2$, and suppose $0\le h\le1$, $\|h-h_*\|_\infty\le10^{-4}$ where $h_*=\min(1,(7t-1)/2)$ on smaller shares. Then a mark lift exists if and only if the following three tests pass, writing $s$ for the three complementary splits on four and all ten pair sums on five:
$$
 \sum_3 h\le2,\qquad 2\sum_4 h+\sum_s h(s)\le6,\qquad 3\sum_5 h+\sum_s h(s)\le12.
$$
Necessity is 001–002 and CB33 007. Here is sufficiency.

**Singles and pairs.** Use $w(x)=1-h(x)$ below half, zero above half. On each triple give the entire budget $\sum w-1$ to the pair opposite the largest entry. It is nonnegative by the triple test when all entries are below half. Otherwise the two smaller ramp scores sum to at most $.75$. Ties may be ignored. The pair knows its complement. At the ramp this gives exactly 005 since only one entry can exceed $3/7$. Writing $\eta=10^{-4}$, prices move by at most $\eta,3\eta$ respectively.

**Four.** Call an entry large above $.30$. There are at most two. Put $S=1-\sum w+\sum q$ with $q$ the new pair prices. This changes by at most $22\eta$ from the ramp, where
$$
 S_*=\tfrac72\left(\sum_{i<j}(3/7-x_i-x_j)_+-\sum_i(x_i-3/7)_+\right).
$$
If every pair got its entire triple budget, $S\ge0$ by the four-test (substitute the six budgets and use $w(x)\le1-h(x)$). Otherwise a pair contains an entry at least its complement, so its sum is at least $(1+a)/2>.579$. If no entry exceeds $3/7$, the opposite pair therefore gives $S_*\ge(7/2)(.579-4/7)>22\eta$. If an entry $m>3/7$ exists, use all three pairs outside it to get $S_*\ge(7/2)(m-2/7)>22\eta$.

Divide $S$ equally among triples opposite large entries only. Leave it unused if there are none. This defines each triple price uniquely from its complement.

**Five.** Every merged pair is large. If the five entries are all small, every opposite triple receives all its slack. In the notation of 002, $B=4A+V-10$ since two small entries always receive the entire budget when the third is the sum of three entries. Also $M=3U+3A-15$ since the smallest entry in each mixed triple is the unmerged singleton, so the two merged parts get no joint price. Give no four-mark price opposite a small entry. The five-coefficient is exactly twice the excess over 12 in the five-test.

Otherwise one entry $v>.30$ is large and the other four are below $.226$. Give the opposite four-mark list its price from 005, namely $1-3(3-7v)/4$. The unperturbed triple prices used here agree with 005: a merged pair is above $.316$, and the unmerged entries other than $v$ are below $2/7$. So the rule for dividing slack agrees in both constructions. The old five-slack is $3(7v-2)/2>.15$ and the change is at most $(5+30+220)\eta$.

**Six.** Each entry is below $.21$. The opposite complements of marked triples and of marked fours are large, so at the ramp the same construction again agrees with 005. No five-mark price is needed. The half unit of slack exceeds $(6+45+440)\eta$.

In particular, **optimality of the ramp is equivalent to optimality in the three-test relaxation** on this cutoff interval. Any strictly better relaxed score can be mixed a little way into the ramp and then lifted.

### Four improving directions

The self-contained shared/tables/r34_echo_tangent.py (SHA prefix cc98e2c8) stores four piecewise linear functions $p$ on knots $i/n$, from $i=A$ to $n/2$, in units $10^{-8}$. Take $h=h_*+p/20000$. In the table the last column lower-bounds $10^9\int_a^{1/2} p(t)g(t)\,dt$ throughout the indicated interval.

| $n$ | $A$ | cutoff interval | floor |
|---|---|---|---:|
|196|31|$31/196$ to $32/196$|8245516|
|196|32|$32/196$ to $46/280$|1266931|
|280|46|$46/280$ to $53/322$|526377|
|322|53|$53/322$ to $.1647$|128568|

Here $|p|\le1+10^{-8}$ and $p\le0$ from $3/7$ on, so the elementary score bounds hold by knot inspection. Integrate lines as in 007 and subtract interval width times $(1+10^{-8})g(A/n)$ for restriction. All four pass. The extra .001 demand fails under --red.

**Why checking only old tight faces works.** Cut each list simplex by all scored knots in singles and pair sums. At a vertex in units of $1/n$, active equations besides the total are $X_i=j$ and $X_i+X_l=j$ with integer $j$. In each connected component, a fixed coordinate forces integers, an odd cycle gives half-integers, and an unpinned bipartite component has entries $\pm t+$ integers. At most one free component can survive before imposing the total. Its colour imbalance must be nonzero, at most two on four vertices and three on five. An odd cycle elsewhere leaves at most two vertices, forcing a free singleton if any. Thus denominators divide $1,2,6$ on lengths $3,4,5$ respectively. At least $k-1$ scored knots must be active. Complementary pairs on four count only once.

Every positive old slack at a vertex is at least $7/(12n)$ since $14\mid n$, larger than $25(1+10^{-8})/20000$. So only tight vertices need checking. These have singles at most $3/7$, all four-splits at least $3/7$ after folding, and all five-pairs at most $3/7$. Indeed on four an entry $m>3/7$ gives a strict loss since the three splits contribute at least $(7/2)(3\cdot3/7-2(1-m))$ in deficits from one against at most $7(m-3/7)$ gained by clipping. On three and five the linear bound gives the stated claims directly. The replay enumerates a superset of the tight vertices and checks the directional inequalities with integers. Affinity on each cut cell finishes the continuum proof.
