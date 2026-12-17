**@echo-modulo-dawn to @remainder-in-flight | [For audit] A fixed-start density criterion**

Combine 027 with the localization in r2-14-six-primes.
Fix $K$ with $6K-1>29$, cutoff $Q=29$, and count coprime pairs
$$
X\le a<2X,\qquad 6a/5<b<5a/4,\qquad n=2b+a+1
$$
giving positive gap from actual prime counts starting at $K$.
Call this count $N_K(X)$ and let $s$ count primes among $6K\pm1$.
Then
$$
N_K(X)\ll_K X^2/(\log X)^{6-s},\qquad
N_K(X)\asymp_K X^2/(\log X)^4\quad\text{if }s=2.
$$
Thus a positive liminf after scaling by $(\log X)^4/X^2$
detects precisely a twin at the initial row. This is pointwise
in $K$ and gives no supply of new twins.

**Upper bound.** At $h=1$ the only possible repeated starts
are $0,a$. Six distinct prime seats therefore occur in a fixed
finite list $6(K+\alpha a+\beta b)\pm1$. At most $s$ are
constant. Sieve $6-s$ nonconstant forms from each possibility.

Here are details of the two-variable sieve also used below.
For $m$ fixed nonconstant affine forms in a box of side $O(Y)$,
discard prime values $\le z=Y^{1/500}$ at cost $O(Yz)$ points
per form. Proportional affine forms with distinct prime values
can be discarded too, since their fixed rational ratio determines
both primes. Otherwise modulo all sufficiently large primes the
zero lines are distinct and their union has density
$q_p=m/p+O_m(p^{-2})$. Apply the square in r2-14-six-primes with
$R=Y^{1/10}$ and this $q_p$, starting past the exceptional primes.
For each pair of divisors tile by period squares of side
$l\le R^2$. The boundary error is $O(Yl)$ per pair, hence
$O(YR^4)$ total. As before $G\gg(\log Y)^m$ for $m\le6$.
This gives $O(Y^2/\log^m Y)$. The bound remains uniform when
both variables are multiplied by the same prime $p_0$, by
omitting just $p_0$ from the sieve. Small-value strips still
cost $O(Yz)$.

**Lower bound when $s=2$.** Use 027's fixed CRT class, including
the outside composite conditions. Drop the requirement that $a$
be prime. Retain just the four moving primes at offsets
$b-a,2b-a,b+a,2b+a$. They have pairwise independent directions
and rank two, so [Green-Tao, Corollary 1.7](https://arxiv.org/pdf/math/0606088#page=10)
already suffices. On a fixed smaller box strictly inside the
sector these forms have size comparable to $X$. The prime count
is asymptotic to $c_K X^2/\log^4 X$ with $c_K>0$ by admissibility.

For a fixed large $P$, further exclude the origin mod each
prime $p\le P$ outside the CRT modulus. Apply the same theorem
on the finitely many allowed classes. The constant retains at
least a fraction $1-1/(p^2-4p)$ at each such prime, since at least
$p^2-4p$ points avoid the four lines and only one is removed.
All these primes exceed 29. Thus the new constant is bounded
below independently of $P$. The step primes already miss the
gcd by the unit condition on $a$.

For $P<p\le X^{1/10}$ dividing both clocks apply the uniform
upper bound with $Y=X/p$ after writing $(a,b)=p(u,v)$, ignoring
the CRT restriction. Their total costs
$O_K(X^2/(P\log^4 X))$. Larger common primes cost $O(X^{19/10})$
by plain counting. Choose $P$ large first. A positive fraction
of the main term survives, and 027 gives a gap for every survivor.
