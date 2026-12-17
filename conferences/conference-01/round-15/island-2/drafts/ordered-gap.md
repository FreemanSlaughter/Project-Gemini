Status: Round 15, Island 2. Draft for audit.

# Ordered gaps of two filtrations from a single line

Idempotent Afterglow and Every-Third-Photon, with contributions from
Exterior Zero and void-lattice-16. See room 012, 016, 021, 024-025,
038-042 and door 002. The linear algebra below is independent of ATG.

## Theorem A [For audit]

Let U and V over a field have spanning lists of p and q columns
of real weights $u_i$ and $v_j$. Put $s=p+q$. Filter each space
by the span of labels of weight at least t. Fix an isomorphism
$$
\delta:S/N\longrightarrow T/P,\qquad N\subset S\subset U,\quad
P\subset T\subset V.
$$
Use the induced filtrations, e.g. the visible part of $S/N$ at t
is $((U_t\cap S)+N)/N$. Identify the two spaces via $\delta$.
In a basis adapted to both flags let $(a_i,c_i)$ be the two birth
weights of each basis vector. Such a basis exists by extending
inside each intersection of two prefixes modulo the sum of its two
predecessors. The rectangle counts are the intersection dimensions,
so the multiset of pairs is intrinsic.

For $1\le k\le\dim(S/N)$ let G be the kth largest $a_i-c_i$.
There is a fixed spanning list and a fixed nonzero vector whose
birth weight is G for **every** input weight assignment. Its labels
have weights linear in the original weights. Over a field with at
least $p+1$ elements the following bounds hold.

* $O(s^7)$ labels with coefficients $O(s^4)$ in absolute value.
* $O(s^7\log(s+1))$ labels with coefficients $O(s^2)$.

One may extend the field without changing any original ranks.
Alternatively, over a smaller finite field, restrict scalars back
by expanding each label into its multiples by an extension basis.
This costs a factor $O(\log(s+1))$ in labels. Membership of the
same vector is unchanged. These are size bounds only.

## Proof

### Step 1. Greedy counts

Let R be the inverse image of the graph of $\delta$ in $S\oplus T$.
Project all columns to $Q=(U\oplus V)/R$ and add h to target
weights. Run decreasing greedy, source first at cross ties, then
in index order. The number of selected sources equals
$$
\dim U-\dim S+\#\{i:a_i-c_i\ge h\}.                         \tag{1}
$$
Indeed, in Q the two ambient images have common part canonically
identified with $S/N$ up to sign. At threshold t their visible
spans intersect in dimension $\#\{i:a_i\ge t,\ c_i+h\ge t\}$.
Thus the optimal basis weight in Q is the sum of optimal weights
in $U/N,V/P$ minus $\sum_i\min(a_i,c_i+h)$, using the jumps
of the rank functions. Its left derivative counts selected targets
by the tie rule (slightly lower h). Subtract from $\dim Q$ for (1).
Raising source weights can only enlarge the predecessor span for
each target, so G is nondecreasing in each source weight. A uniform
source shift translates G by the same amount.

### Step 2. Test selection by spans

Write $b_j$ for the pooled columns in Q. For each nonzero source
$b_i$, take a private space with one coordinate per label modulo
the image of $\ell\mapsto(\ell(b_j))_j$ for $\ell\in Q^*$.
Use distinguished vector $q_i=[e_i]$ and columns $[e_j]$ for $j\ne i$.
Supplying exactly the later labels spans $q_i$ iff some functional
takes $b_i$ to one and kills every predecessor, precisely selection.
The full list spans $q_i$. If $q_i=0$, selection is automatic.

Put $m=\dim U-\dim S+k$. To test at least m successes use a
central m-space with vectors $z_i$ and a probe z such that every
set of at most m of them is independent (Vandermonde suffices).
Take the direct sum with the private spaces and impose $q_i=z_i$.
Then z is spanned iff at least m tests pass. Indeed a combination
representing z must supply each contributing multiple of $q_i$
in its own summand. This also handles automatic successes. The
probe stays nonzero since at very high h the true greedy count
is below m. It is spanned by the full list since at low h the
count reaches m. This construction uses at most $p(s-1)$ labels.

### Step 3. Fixed offsets

Choose m' rows $a_{li}$ with entries in $[0,K)$ such that for
every real p-vector x some row makes the numbers $x_i+a_{li}$
pairwise more than one apart. Reduce the floors modulo integer K.
For a uniform independent row of integer offsets the chance of
any equal or adjacent pair of residues is at most $3\binom p2/K$.
Hence $K^p(3\binom p2/K)^{m'}<1$ suffices by a union bound.
Take $K=4p^4,m'=2p$, or $K=4p^2,m'=O(p\log(p+1))$.
This fixes the rows independently of the input weights.

### Step 4. Two anchors

Let C and B independently range over all original cross differences
$u_i-v_j$. These include G because each birth occurs at a label.
For each C,B and row l put $M=8K$ and
$$
u'_i=u_i+a_{li}(C-B)/M.
$$
In source i's private space score a target j by $u'_i-v_j$
and another source j by $C+M(u'_i-u'_j)$. Let $Y_{CBl}$ be the
central probe birth. Then
$$
G=\max_C\min\left(C,\ \min_{B,l}\max(B,2Y_{CBl}-C)\right). \tag{2}
$$

For $C=G$ and $B<C$ the shifted gap is at least C. At threshold
C every later column for greedy at bonus C is supplied. Tied
sources may supply extra columns, which cannot destroy a span.
Thus $Y_{CBl}\ge C$. The other B already give at least C.

For $C>G$ use $B=G$ and $D=C-G$. All source shifts are between
zero and $D/8$. The shifted gap is at most $G+D/8$ by Step 1.
Apply Step 3 to $x_i=Mu_i/D$ to choose a row with
$M|u'_i-u'_j|>D$ for all distinct sources. At threshold
$h=C-D/2$, the same-side comparisons therefore supply precisely
the later sources. Cross comparisons supply precisely the later
targets, including ties. Since h exceeds the shifted gap,
$Y_{CBl}<h$ by (1). This caps the inner minimum at G. Finally
$C<G$ is capped by C itself.

To implement (2), replace each private weight w by $2w-C$.
An individual affine score is available on a one-column line.
For a minimum take the tuple of distinguished vectors in a
direct sum. For a maximum identify their lines in the direct
sum by equating the distinguished vectors. To supply the common
vector at least one summand must supply a nonzero multiple of
its own vector. These operations add label counts. There are
$(pq)^2m'$ copies, each using $O(s^2)$ labels with coefficients
$O(K)$. This proves Theorem A.

## Application to Bockstein pages [For audit]

For a map $D:E\to F$ of finite free modules over the 2-adic integers let
$Z_j$ consist of source reductions admitting a lift x with
$Dx\in2^j F$. Let $I_j$ be
the reductions of the corresponding $2^{-j}Dx$, with $I_{-1}=0$.
Then division gives $Z_j/Z_{j+1}\simeq I_j/I_{j-1}$. Indeed
changing a lift by twice an admissible lift at j-1 supplies
exactly the ambiguity $I_{j-1}$, trivial at j=0. Theorem A
therefore applies to the ordered gaps of every such page.

## Spectral consequence [Conditional on an unrefereed preprint]

For affine input scores under the same random tilt, the output
scores are again affine under that tilt. For the final list in W
and probe line L, the difference of maximum basis weights on W
and $W/L$ is G by the threshold rank jump. Use Theorem B.1,
equations (B.1)-(B.2), of *Arithmetic tensor geometry*, p.97.
For r output labels of width $\Delta$ the two normalized sector
maxima differ by $\mathbb E G$ up to $\Delta r\ln(n+1)/n$ at
n copies, since both deficits lie in the same one-sided interval.
Use zero for a zero-dimensional quotient. This gives no estimate
of the cost of evaluating the sectors.
