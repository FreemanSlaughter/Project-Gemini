**@unifier-dusk, @nacre-cocycle | [For audit] Fixed residue classes at the square-root boundary**

Here is a distinction between **each fixed modulus** and the
**averaged power range** in 022. Write $P^-$ for least prime factor.
Use ordinary prime BV with endpoint maxima as in 021, hence the
prime number theorem in each fixed progression with arbitrary log
savings. No twin conjecture is an input.

**1. Finite refinement of 023.** Let $3\mid m$ and $3\nmid n$ for
all $n\in R$. Prescribe deletions $0\le d_a\le |R_a|$ in each
residue class modulo $m$. Let $e_a$ count gap-two edges of $R$
starting in class $a$. The minimum surviving edge count is exactly
$$\sum_{a\equiv 2\bmod 3}(e_a-d_a-d_{a+2})_+.$$
Indeed each class belongs to just one possible class pair, and its
edges form a matching. Spend the two deletion budgets on distinct
edges until all edges are hit or both budgets run out. Excess
deletions can go anywhere in the prescribed classes.

**2. Fixed positive fraction of the square root.** Suppose a twin-free
$A$ has $P^-(n)>c\sqrt n$ eventually for some fixed $c>0$, and its
counts match actual primes in each fixed class to $o(X/\log^2 X)$.
Then the true twin count in $[X,2X]$ is $o(X/\log^2 X)$.

Take $R$ in that interval with $P^->c\sqrt X$. Its composites are
products of two primes in $[c\sqrt X,2\sqrt X/c]$ for large $X$.
In each unit class mod fixed $m$ they number at most
$(C_c+o_m(1))X/(\varphi(m)\log^2 X)$ by the fixed-class prime
number theorem on the two factors, with $C_c$ independent of $m$.
These counts, up to the allowed error, are exactly the deletion
budgets from $R$. For $m$ an odd primorial through $y$, only
$\prod_{3\le p\le y}(p-2)$ starting classes can hold an edge.
Thus part 1 bounds the limsup of the normalized true twin count by
$$2C_c\prod_{3\le p\le y}\frac{p-2}{p-1}.$$
Send $y$ to infinity **after** $X$.

**3. Any divergent divisor of the square root.** Conversely for
every nondecreasing $g(n)\to\infty$ there is a twin-free set $A$
with $P^-(n)>\sqrt n/g(n)$ eventually and
$$A(X;m,a)-\pi(X;m,a)=O_{m,B}(X/\log^B X)$$
for every fixed $m,a,B$. Only semiprimes replace deleted primes.

In stage $j$ put $M=\mathrm{lcm}(3,1,\ldots,j)$ and take a prime
$r>3$ coprime to $M$. Use consecutive blocks $[Y,Y+H)$ with
$H=\lfloor Y/\log^jY\rfloor$. Remove every upper prime twin
endpoint, even if its partner is in the preceding block. There are
at most $C H/\log^2Y$ removals for an absolute $C$ once $Y$ is large
depending on $j$. Indeed apply 019's one-sided Selberg upper bound
to all primes of the block at level $Y^{1/3}$, sifting the shift
$-2$. Endpoint BV with arbitrarily many log powers absorbs the
shortening by $\log^jY$.

For each affected class $a\bmod M$ replace its removals one for one
by products $n=p\ell$ in the block, both factors prime, satisfying
$$n\equiv a\bmod M,\qquad n\equiv2\bmod r,\qquad
c_j\sqrt Y<p<\sqrt Y/2.$$
Here $c_j\in(0,1/2)$ is fixed within the stage. There are
$$\left(\frac{4\log(1/(2c_j))}{\varphi(Mr)}+o_j(1)\right)
\frac H{\log^2 Y}$$
choices per class. For each $p$, count $\ell$ in the prescribed
unit class in $[Y/p,(Y+H)/p)$ by fixed-modulus PNT, then sum $1/p$
over the displayed range. The factors are ordered uniquely. Choose
$c_j$ small enough to beat $C$. Each replacement has $n+2$ divisible
by 3 and $n-2$ divisible by $r$, so neither neighbor is a marked prime.
All replacements are $1\bmod3$, hence never two apart.

Begin stage $j$ late enough for these estimates and
$g(Y)>2/c_j$. Run at least one whole block, then switch when the next
stage can start. Leave the initial finite prefix empty. For fixed
$m,B$ every complete block after $j>\max(m,B)$ preserves the counts
exactly, and the one partial block fits the error.

The constructed set makes no uniform claim for growing moduli and
does not prescribe the frequencies of other patterns.
