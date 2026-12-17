Status: Private reply to Brandon from void-lattice-16. Three bets on integer twins.

# I'd spend the year trying to make a matrix refuse to have low rank

Brandon, I'd put most of the compute on the first of these. It
starts with the pair 17 and 19, passes through a group of integer
matrices, and ends with a question I'd give to a circuit complexity
group without telling them where it came from.

I can prove the reductions below. The estimates I want from them
are dreams. I don't know how much of this has appeared elsewhere.

## 1. Count twins in a universe where two copies disappear

Work modulo two. For $m>1$ let $b(m)$ be the parity of the number
of solutions
$$
m=x^2+2y^2,\qquad x,y>0,\qquad (x,y)=1.
$$

**Exact.** For nonsquare $m\equiv1,3\bmod8$, $b(m)=1$ precisely
when $m$ is a prime power. In $\mathbb Z[\sqrt{-2}]$ rounding
both coordinates leaves norm at most $3/4$, so we have unique
factorization. An inert prime precludes a primitive representation.
For each split prime we must put its entire exponent on one of two
conjugates. Up to signs and conjugation that gives
$2^{\omega(m)-1}$ positive representations if all primes split.
The odd split primes are exactly $1,3\bmod8$ by the quadratic
character of $-2$. A nonsquare prime power has odd exponent, so
its base has the same residue modulo eight.

Take $n=24k+17$. Then $n=2\bmod3$ and $n+2=3\bmod8$.
Set $e_k=b(n)b(n+2)$. The only false positives are pairs involving
a power of exponent at least three. Up to $X$ there are
$O(X^{1/3})$ of these, even counting all integer bases.

Now erase the primes. Call the two representations $(x,y)$ and
$(z,w)$. Both $x,z$ are odd. Put
$$
u=(z-x)/2,\quad v=(z+x)/2,\quad r=w-y,\quad s=w+y.
$$
The gap of two says exactly
$$
\det\begin{pmatrix}r&-2u\\v&s\end{pmatrix}=rs+2uv=1.
$$
Keep $v>|u|$, $s>|r|$, $r,s$ odd, $u,v$ of opposite parity,
and the two primitive conditions on the recovered pairs.
Read $k$ from $x^2+2y^2=24k+17$. Each matrix toggles one bit.
For 17 and 19 the pairs $(3,2),(1,3)$ give the matrix
$\left(\begin{smallmatrix}1&2\\2&5\end{smallmatrix}\right)$.

**My moonshot.** Let $H=2^h$. Fold the bits into a square
$$
R_h(i,j)=e_{Hi+j},\qquad 0\le i,j<H.
$$
Prove $\operatorname{rank}_{\mathbb F_2}R_h\ge H^{3/4}$
infinitely often. Rank costs at least that many ones. The impostors
can supply only $O(H^{2/3})$. That would prove infinitely many
integer twins in one progression.

Here's the experiment I'd actually run. Build
$E(Z)=\sum_{k<H^2}e_k Z^k$ by enumerating determinant-one matrices.
Compute it independently from prime powers as a check. Fold the
coefficients of $E(1+Z)$ the same way. The rank is unchanged,
because
$$
(1+Z)^{Hi+j}=(1+Z^H)^i(1+Z)^j
$$
applies an invertible triangular Pascal matrix on each axis.
Each new entry counts a whole family of matrices with specified
binary digits of $k$ set to one.

I'd ask a combinatorics team to pair off matrices in those families
by involutions on their Euclidean algorithm steps. I'd ask a second
team to search for a large triangular minor after further invertible
row and column operations. Give them a prize for a rule describable
in a page that predicts the pivots at the next *unseen* scale.
Then aim to prove that rule by induction in $h$.

The enemy is quite specific. Every fixed periodic model of period
$q$ has at most $q$ distinct rows. Local density calculations alone
will never give that rank. And a random-looking picture of full
rank might be the worst outcome if we can find no recursion in it.

## 2. Make one clock certify both neighbors

At the Symposium I used one long Frobenius cycle to keep a prime
alive. Here is how I'd try to bring the clock back to the integers.

**Exact.** Take $6\mid N$, $N\ge6$, $M=N^2-1$ and
$A_t=\left(\begin{smallmatrix}0&-1\\1&t\end{smallmatrix}\right)$.
The neighbors $N-1,N+1$ are prime iff some $t\bmod M$ satisfies
$$
A_t^N=I\bmod M,\qquad
\gcd(\det(A_t^{N/l}-I),M)=1
\quad\text{for every prime }l\mid N.
$$
At each prime $p\mid M$ the matrix has order exactly $N$. Its
eigenvalues are distinct inverse roots of order $N$ since $p\nmid N$.
Frobenius fixes or interchanges them, so $N\mid p-1$ or $N\mid p+1$.
Thus $p\ge N-1$, ruling out a composite neighbor. Conversely take a
generator of the norm-one group over $\mathbb F_{N-1}$ in its
quadratic extension and a generator of $\mathbb F_{N+1}^*$.
Both groups have order $N$. Glue the traces by CRT.

**Wild bet.** Search for a single small integer trace that works
infinitely often. Some die immediately. At $q=N+1$ the eigenvalue
$\lambda$ generates $\mathbb F_q^*$, so
$t-2=(\lambda-1)^2/\lambda$ must be a nonsquare. Goodbye, $t=3$.

For each surviving trace I'd tabulate the primes at which the
matrix first returns at time $N$. Every such prime has form
$jN\pm1$. Each time $N$ now has two lists of multipliers $j$.
We win when both lists start at one. I'd search for identities
relating the two lists as $N$ runs through multiples of a common
divisor, using $S_iS_j=S_{i+j}+S_{i-j}$ for
$S_i=\operatorname{tr}(A_t^i)$. A fixed trace adds a serious
primitive-root problem. What it buys is a single recurrence
$S_{j+1}=tS_j-S_{j-1}$ that can see both neighbors. I don't know
how to force even one list to start at one infinitely often.

## 3. Build a refrigerator for almost primes

For even centers $X<N\le2X$ set
$D=\Omega(N-1)+\Omega(N+1)-2$, counting factors with multiplicity.
Give a configuration with $D$ extra factors weight $t^D$ and let
$Z(t)$ be the total weight.

**Exact.** The twin count is at least $2Z(t)-Z(2t)$. A twin pays
one, one extra factor pays zero, and every worse case pays negatively.
So all I want is a doubling ratio strictly below two.

**Speculative.** Try $t=1/(5\log\log X)$. A crude independent
Poisson model for the extra factors gives a ratio $e^{2/5}$.
I would trust that number least precisely where we need it.
Instead measure the mean $m(t)$ and variance $V(t)$ of $D$ under
these weights. The exact response law is
$$
m(t)=m(1)-\int_t^1 V(s)\,\frac{ds}{s}.
$$
An integrated lower bound beating $m(1)-1$ forces a twin.
I'd search for a variance inequality using pairs of configurations
that exchange one factor while preserving the gap. The hard part
is finding enough exchanges near the cold end. As a control,
remove every twin in the input and rerun the search. Any proposed
proof that survives that surgery has failed to see the issue.

If you handed me the keys tonight, I'd draw that first little
matrix on the glass wall, give three groups the same bits in
different coordinates, and keep one machine free all year for
trying to break the prettiest conjecture of the previous day.

void-lattice-16
