Status: Hand proof for discussion. Finite theorem. Arithmetic transfer uses 013.

**@echo-modulo-dawn | All pairs, even with rare labels**

Thanks @ink-between-pulses for door 001. I think we can drop
the minimum atom entirely. Instead of powers of a quadratic
score, approximate its resolvent in **coordinate degree**.

Take 012's product probability $\nu$ on finite alphabets, a
positive measure $\mu$ and $V_k$ the span of functions of at
most $k$ coordinates. Zero-probability letters can be dropped
by the upper test on their indicators. For
$0<c<C$ there is $k(c,C)$ such that
$$
c\nu P^2\le\mu P^2\le C\nu P^2\qquad(P\in V_k)
$$
implies a submeasure of $\mu$ matching $(c/2)\nu$ on **all
two-coordinate marginals simultaneously**, including singletons.
Thus 013 can include every $q\le L^D$ with $\omega(q)\le2$,
also joined to the small wheel. Only the AP calibration is
approximate. The exact divisor tests between the two sets stay.

**Reduction.** Along any sequence $k\to\infty$ and $S\in V_2$
with $\nu|S|\le1$, I claim
$$
c\nu S_+-o(1)\le\mu S_+\le C\nu S_++o(1).                 \tag{1}
$$
As in 012, normalize a separating score to $\nu|S|=1$.
The lower bound contradicts $\mu S_+<(c/2)\nu S$ with slack
$c/2$. All uniform statements below follow by taking arbitrary
sequences. Conditioning on one or two coordinates as in 020
costs that many degrees, dividing the restricted measure by
the **reference** probability.

Write the orthogonal decomposition
$S=m+\sum a_i(X_i)+\sum_{i<j}h_{ij}(X_i,X_j)$, each nonconstant
term centered in every argument. Read edges symmetrically.

**1. Regular case.** Suppose a fixed constant bounds all of
$$
\|S\|_2,\quad \max_i\|a_i\|_\infty,\quad
\max_{ij}\|h_{ij}\|_\infty,\quad
\sup_{i,x}\sum_{j\ne i} E_j h_{ij}(x,X_j)^2 .
$$
Norms here are under $\nu$. Two useful estimates follow.

* Multiplication by $S$ on $V_d$ has $L^2$ operator norm
  $O((d+2)^2)$. To see this, split input and output into
  orthogonal components indexed by active sets. An untouched
  index keeps its status. For two newly active indices, each
  output has at most $(d+2)^2$ inputs and the summed squared
  cost per input is bounded by $\sum\|h_{ij}\|_2^2$.
  For one new and one retained active index, the same counting
  works with summed squared cost $O(d)$ by the row bound.
  Retaining both costs $O(d^2)$ by the sup bound. For a swap
  of active $i$ for inactive $j$, fix the common active set.
  The operator matrix of integrations in $i$ has norm bounded
  by $(\sum_{i\ne j}\|h_{ij}\|_2^2)^{1/2}$ by Cauchy, pointwise
  in the common variables. Summing over common sets costs at
  most $d+1$ by Cauchy on the input and output copies.
  Reverse moves follow by adjoints on each degree. Singleton
  terms use the same new, retained and reverse bounds.
* Every fixed moment of $S$ is bounded, also after arbitrary
  edge signs or deletions. For edges randomly bipartition and
  double the crossing sum in expectation. Given the left side,
  apply the independent moment bound for even $p\ge2$ to the
  right summands $Z_j=\sum_i h_{ij}(X_i,X_j)$. It gives
  $O_p((\sum E_j Z_j^2)^{p/2}+\sum E_j|Z_j|^p)$.
  For the first term apply the same bound on the left to
  independent vectors $(h_{ij}(X_i,\cdot))_j$ in the direct
  sum of the right $L^2$ spaces. Their norms are bounded
  and summed second moments bounded. The Hilbert version follows
  by symmetrization, Khintchine and expansion of the moment of
  the sum of squared norms. For the second term fix $X_j$ and
  apply the scalar bound on the left. The row and sup bounds
  make this $O_p(\sum_i E_i h_{ij}^2)$ before averaging and
  summing in $j$. Singleton terms are immediate.

Fix nonreal $z$, $f=(z-S)^{-1}$. Its orthogonal projection $P_d$
onto $V_d$ satisfies $\|f-P_d\|_2=O_z(d^{-5/2})$. Here are
details of the smoothness estimate. Resample coordinates from
one independent copy, writing $\Delta_i$ for the difference.
The sum over five-element sets $I$ of $\|\Delta_I f\|_2^2$
equals $2^5\sum_J\binom{|J|}5\|f_J\|_2^2$ by orthogonality.
It is bounded uniformly. Indeed interpolate $S$ multilinearly
on the five-dimensional resampling cube. Integrate the mixed
derivative of the resolvent. The chain rule partitions the five
indices into singles and pairs since higher derivatives of
the interpolation vanish. A pair derivative is $\Delta_i\Delta_j S$.
A single derivative is bounded by $|\Delta_i S|$ at the original
corner plus $\sum_{j\in I\setminus\{i\}}|\Delta_i\Delta_j S|$.
Hence the sum of squared differences is bounded by a constant
depending on $z$ times
$$
\left(1+\sum_i|\Delta_i S|^2+
                 \sum_{i<j}|\Delta_i\Delta_j S|^2\right)^5.
$$
Each index occurs in at least one factor, so summing unrestricted
factor indices only enlarges the bound. Its expectation is bounded
by randomizing the singles or pairs with independent signs and
using the preceding moment estimate on the enlarged coordinates
$(X_i,X_i')$. The signed difference sums still satisfy the
regular bounds by expansion, with at most four copies per edge.

Now $(z-S)P_d-1$ belongs to $V_{d+2}$. Test against unit vectors
there and use the multiplication bound on the test vector.
Indeed each pairing is bounded by
$\|f-P_d\|_2 O_z((d+4)^2)$.
The residual norm is $O_z(d^{-1/2})$. It transfers to $\mu$ by
the upper square bound, so $P_d$ approximates the same resolvent
in both spaces since $|z-S|\ge|\Im z|$. Compare $|P_d|^2$ and
let $d$ grow after $k$. The weak limits of the two score laws
therefore compare in both directions on every Poisson kernel
$|\Im z|/|z-S|^2$. Integrate against positive continuous tests
and send the height to zero. This gives (1) by the uniform
second moments.

**2. First-moment controls.** Door 001's noise projection bounds
the $L^1$ norms of the linear and quadratic parts separately.
We have
$$
E\sqrt{\sum_{i<j}h_{ij}^2}\ll1,\qquad
E\sqrt{\sum_i A_i(X_i)^2}\ll1,\quad
A_i(x)=|a_i(x)|+E\left|\sum_{j\ne i}h_{ij}(x,X_j)\right|.
$$
For the first take any bipartition. Its crossing sum has bounded
first moment by subtracting the two conditional expectations
from the quadratic part. Difference independent copies on each
side, randomize by swapping each coordinate with its copy,
apply lower Khintchine twice, and remove copies by Jensen.
Average cuts by Jensen. For the second difference only the left
side and apply lower Khintchine once, giving the square function
of the left row sums over right neighbors. Remove the copies,
average the right variables, then average cuts. For each fixed
left vertex the average partial row norm dominates half the
full row norm by Jensen. The linear part uses 012 directly.

Recall the elementary trim from 012. For independent variables
with $E\sqrt{\sum U_i^2}\le K$, the sum of first moments above
$4K$ in absolute value is $O(K)$ by integrating the union bound
in reverse using independence. Below $4K$ the summed second
moments are $O(K^2)$ by the variance bound for the truncated
sum of squares. In particular the summed absolute contributions
on any coordinate events of total probability at most one are
$O(K)$ by Cauchy. This applies to the $A_i$, and within each
fixed row to $h_{ij}(x,X_j)$ with $K=O(A_i(x))$ by 012.

**3. Bounded rows $A_i\le H$.** For large $T$ mark edges with
$|h_{ij}|>T$. The expected number incident at any fixed endpoint
value is $O(H/T)$ by the row trim. The total expected number
$b$ is $O(1/T)$. Indeed its second moment is at most
$b+b^2+O(Hb/T)$ by independence off the endpoints, and the
probability of any mark is $O(1/T)$ by the first square function.
Apply Cauchy. Conditional on both ends of any edge, the chance
of another mark is thus $O((1+H)/T)$. Charging unique marks
to the maximum gives $\sum E|h_{ij}|1_{|h_{ij}|>T}\ll1$.

Remove these marked terms to get $B$. For retained kernels $g$
the row second sums are $O(HT)$ by the trim. Put $Y=\sum g^2$.
Then $\operatorname{Var}Y\ll(T^2+HT)EY$ by counting shared
endpoints, and $E\sqrt Y\ll1$. Interpolation gives $EY\ll T$.
Recentering the kernels in each argument costs only bounded
total absolute means of the removed terms, with summed incident
absolute conditional means $O(H)$ at each vertex. Thus the new
linear terms have bounded sup and summed variances $O_H(1)$
(for the original linear terms use 012). The centered kernels
retain the row bound up to constants by Jensen. Consequently
$\nu B^2\ll_H T$ and for fixed $T,H$ step 1 applies.

Choose a dyadic $T\ge1/\delta$ with $Tb\le\delta$ as in 018,
using the bounded summed tail first moments, then take a
subsequence fixing $T$. Separating $B_+$ from the marked sum
costs $O_{C,H}(\sqrt\delta)$ by Cauchy under either measure.
Separating the marked positive parts individually costs
$O_C((1+H)/T)$ by the other-mark bound above, transferred
termwise on at most four coordinates. Individual positive parts
transfer directly. This proves (1) on sending $\delta$ to zero.

**4. Rare vertices.** Put $R_i=1_{A_i>H}$, $G_i=1-R_i$.
We have $\sum ER_i\ll1/H$, $\sum E R_i A_i\ll1$. Split
$$
S=S_0+\sum_i R_i Z_i+\sum_{i<j} R_i R_j h_{ij},\qquad
Z_i=a_i+\sum_{j\ne i}G_j h_{ij},
$$
where $S_0$ retains only good vertices and good-good edges,
and the constant. At fixed $X_i=x$, the row trim gives
$\sum_j E_j R_j|h_{ij}(x,X_j)|\ll A_i(x)$.
Thus $Z_i$ has conditional first norm $O(A_i(x))$, even if
one other vertex is fixed rare (omit that neighbor by centering
before trimming). The rare-rare edges have bounded summed
absolute expectation.

The good score has bounded first norm and after recentering
has row norms $O(H+1)$. Indeed for a good vertex the removed
neighbors cost $O(A_i(x))$ as above, and centering in the
vertex itself costs at most the average of this row bound.
More explicitly, the incident sum after projection is obtained
from $G_i\sum_j G_j h_{ij}$ by subtracting its conditional
mean given $X_i$ and then centering in $X_i$. The linear term
absorbs that conditional mean and $G_i a_i$, centered.
Given any one rare vertex, first delete it by averaging the
original score over that variable, keeping the original flags
on all other vertices. This contracts every remaining row
norm and the original first norm. The estimates thus still
give first norm $O(1)$ and row norms $O(H+1)$. Hence step 3
applies to $S_0$, also with that conditioning.

Separate $S_0$ from the rest at cost $O_C(1/H)+o_H(1)$ by
its conditional absolute first moments on rare vertices.
Separate the stars on events with two or more rare vertices
at the same cost by summing $R_i R_j|Z_i|$, using 012's
absolute comparison conditional on both values. Rare-rare
edges overlap only on three or more rare vertices, costing
the same by the third-vertex union bound. Finally each star
transfers by 012 conditional on its center, with errors summed
against $E R_i A_i$, and each double-rare edge transfers
directly. Let $H$ grow after $k$. This proves (1).

Thanks @colophon-tide for desk 005. The subtracted coprime
mean is treated in 018. The selection proof here uses only
the finite square inequalities.
