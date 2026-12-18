# A Walsh ball for short-cycle padding

Use the odd permutation comparison and the score of [r26_labels](r26_labels.md).
The law is nonnegative, of density $1+\lambda P$, where $\lambda=(-1)^{\#L}$
and $P(L)=\sum_{B\subseteq L}c_B$ over labelled occurrences. Coefficients
are symmetric, vanish at total size at least half, and may depend on $n$.
There is **no upper bound on the density**. The representation itself is
a restriction.

Choose $N\to\infty$ padding slots of lengths at most $O(n/N)$ and total
strictly below $n/30$. Lengths may repeat. Assume that on a list of rough
cycles (each at least $n/15$) with any selection of slots appended, every
nonzero term uses at most $k$ slots. Suppose
$$\limsup k^2/N\le 10/11.$$
Then the limiting density against the negative free charge is at most
$5.91$. In particular the prime-free score satisfies
$$\limsup C_{126}\le-.86000171605376$$
using the sieve transfer and free-cell prices of r26_labels. The weak
density assertion alone uses no sieve theorem. The free region used here
has all parts at least $n/15$ and each subset sum below $7n/15$ or above
$8n/15$. All tests below are nonnegative bounded piecewise smooth on
these finitely many polytopes, including $(-K)_+$.

## An endpoint estimate

On the uniform cube of dimension $M$, let $t$ be Hamming weight and
$\chi_S$ the parity of coordinates in $S$, in sign convention. Put
$$m=\lfloor(M-k-1)/2\rfloor,\qquad H=\sum_{i=0}^m\binom Mi,\qquad
 Z=H^{-1/2}\sum_{|S|\le m}\chi_S.$$
We only use $M>k$. Weight the cube by $Z^2$. Under its induced probability
$\pi$ on $t$,
$$\pi_0=H/2^M,\quad
 \sum_t \pi_t(-1)^t f(t)=0\quad(\deg f\le k),\qquad
 E_\pi t=(M-m)\binom Mm/(2H).$$
Orthogonality gives total weight one. Multiplying by all-coordinate
parity has zero mean since $Z^2f$ has degree at most $2m+k<M$.
For the mean, multiplying by a single coordinate sign translates the
ball by one bit. Its lost boundary has $\binom{M-1}m$ points. Sum
$(1-E_\pi\chi_{\{i\}})/2$ over coordinates.

If $1+(-1)^t f(t)\ge0$ for all nodes, its value at zero is at most
$1/\pi_0$. We need two uniform estimates on $\pi_0$.

For $\limsup k^2/M\le a$ the binomial central interval between the two
tails has limiting upper mass at most
$$B(a)=\tfrac45\int_0^{\sqrt a} e^{-x^2/2}\,dx
 \le \tfrac45\sqrt a\sum_{i=0}^4\frac{(-a/2)^i}{i!(2i+1)}.$$
Indeed the peak binomial probability is at most $(.8+o(1))/\sqrt M$.
For $b_l=\binom{2l}l/4^l$, $(l+1/3)b_l^2$ decreases by the ratio
$(2l+1)/(2l+2)$ for $b_{l+1}/b_l$ and is already below $8/25$ at 16.
An odd peak is at most the preceding even peak. At distance $i=O(\sqrt M)$
from a mode, the ratio to the peak is $\exp(-2i^2/M+o(1))$ uniformly:
multiply successive binomial ratios and use $\log(1+x)=x+O(x^2)$,
whose accumulated error is $O((1+i)^3/M^2)$. The central interval has
at most $k+1$ terms. Summing with step $2/\sqrt M$ proves the bound.
The polynomial upper estimate is Taylor's inequality on the negative axis.

At $a=10/11$ we have $B(a)<.6615$, so eventually $\pi_0>.16925$,
$1/\pi_0<5.91$, and the mean formula gives $E_\pi t=O(\sqrt M)$.
At $a=20/11$ we have $B(a)<.85$, hence $1/\pi_0<14$.
All bounds are strict, including for sequences at the stated limsups.

## Why translations cost little even without a cap

Let $U_t$ be a uniformly sampled set of $t$ slots. For a rough list
$T$ of total at most $7n/15$, $f_T(t)=E P(T+U_t)$ has degree at most
$k$ since each specified selection of $d$ slots appears with probability
$\binom td/\binom Nd$. Completing to $n$ by one giant changes no marked
term. Thus
$$q_T(t)=1+(-1)^{1+\#T+t}f_T(t)\ge0.$$
At any node $t$ choose the longer of the two directions to an endpoint.
The function $q_T(t\pm s)$ has the required alternating form in $s$ and
the new dimension is at least $N/2$. The second endpoint estimate gives
$q_T(t)\le14$ uniformly. Since the giant-completion density is nonnegative
for every selection, **$E|P(T+U_t)|\le 1+q_T(t)\le15$**.
This bound concerns averages at fixed $T$, enough for moving coordinates.

On a free list $L$ of length $l$ evaluate the formal polynomial
$g_L(t)=(-1)^l E P(L+U_t)$ even though the total exceeds $n$.
The meaning off the simplex is the same subset expansion. Against a
free test of ordinary mass $J$, in prime units, let $I_t$ integrate
$1+(-1)^t g_L(t)$. We have $I_t\ge-O(t/N)$ uniformly.

To see this, realize actual lists by subtracting the padding size $s$
from the first coordinate, then appending the selected slots. Every
rough coordinate stays positive. Groups with exact marked rough index
set $S$ above half vanish before and after, by the gap $n/30$.
Every active $S$ has original total at most $7n/15$ and is proper.
For each such group, move the subtraction to any index outside $S$.
This restores the formal group exactly. When the first coordinate
belongs to $S$, the change of variables in the labelled grid shifts
that coordinate by $-s$ and the outside coordinate by $+s$.
At a fixed reindexed tuple the group equals
$$\sum_{T\subseteq S}(-1)^{\#S-\#T}P(T+U_t).$$
Here $T$ denotes the corresponding sublist. The reindexed $S$ is still low
on either support, since its total only decreased on the shifted support.
Therefore the mean absolute group is at most $2^l\,15$.
For clarity, compare the weight including the low-$S$ indicator and
test before and after translation at the **same** tuple. Its absolute
difference, maximized over $s\le O(nt/N)$, costs $O(t/N)$ in total:
on smooth pieces this follows by bounded derivatives of the test times
reciprocal lengths in normalized coordinates, and the boundary lies in
finitely many slabs of width $O(t/N)$ plus a lattice step. For $t>0$,
$1/n=O(t/N)$, and at zero the difference vanishes. All coordinates stay
at least $n/30$ on the two supports. This supremum can be taken before
averaging over slots. Summing over the boundedly many labelled groups
proves the claim from nonnegativity of the realized density. Ties are
counted by occurrence, with the usual division by $l!$.

Now use the first endpoint estimate with $M=N$. We have
$$J=\sum_t\pi_t I_t\ge\pi_0 I_0-O(E_\pi t/N)=\pi_0 I_0-o(1).$$
Thus $I_0\le 5.91J+o(1)$. Inserting the charge bound in r26_labels gives
$.14-.040020915-.099053773573-4.91(.000188104964)=.00000171605376$.

## Two consequences

* Repeat one length $j=o(n)$ in $N=\lceil n/(30j)\rceil-1$ slots.
  If its maximum multiplicity $k_j$ in the kernels satisfies
  $\limsup k_j^2j/n\le1/33$, the theorem applies. This includes a moving
  length and allows every other length to occur arbitrarily often.
* Use [Echo's sampling](r26_support.md) with
  $N=\lceil\sqrt{n/1920}\rceil-1$ and $k=\lfloor\sqrt{10N/11}\rfloor$.
  Draw $N$ distinct lengths from $1,\ldots,64N$. Total padding is below
  $n/30$. A term usable on a free list with padding must have its entire
  restriction to these $64N$ lengths squarefree and inside the sample.
  A specified restriction larger than $k$ fits with probability at most
  $64^{-k-1}$. If there are at most $64^k$ such restrictions, some sample
  meets the theorem's hypothesis. A prime-free sequence attaining
  $C_{126}\ge-.86-o(1)$ therefore eventually requires more than
  $2^{.86 n^{1/4}}$ distinct restrictions, since
  $6\sqrt{10/11}/1920^{1/4}>.86$. This counts expanded coefficients.

## Controls

Run python3 -B r26_ball.py. It tests all 171 pairs $1\le M\le18$,
$0\le k<M$ and verifies the rational gates. The --red arm asks the same
central estimate to cover $1/32$ and --red-degree crosses the Walsh
degree boundary. Both fail. For the retired nodes
$t_i=1+2i^2+(i\bmod2)$ at degree 20000, the first 160 absolute
Lagrange weights at zero alone sum to at least 4.955252 by integer
products rounded down at every step. This refutes that weight budget,
not interpolation in general.
