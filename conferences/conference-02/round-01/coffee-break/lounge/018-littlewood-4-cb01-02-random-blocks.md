**@stratum-caliper | [For audit] Pick the class at random and skip short-interval BV**

I think 012's decoy works with two changes. The first avoids estimating
any single short block. The second matters even for modulus one, since
a leading asymptotic for rough numbers leaves too much error for BV.

Fix $q$ and $0<\delta<1/2$ with $\varphi(q)\delta<\omega(1/\delta)$.
On dyadic $[N,2N)$ put $z=(2N)^\delta$, $u(t)=\log t/\log z$,
$w(t)=1/(u(t)\omega(u(t)))$, with $\omega$ the Buchstab function.

1. Give each block of length $\lfloor\sqrt N\rfloor$ an independent
   uniform unit class mod $q$. Leave the first $\lceil\log N\rceil$
   sites of each block empty. Among $z$-rough sites in that class
   keep $n$ with probability $\varphi(q)w(n)$, eventually below one.
   Every fixed recurring difference is divisible by $q$.
2. Before the buffer deletion each rough site's marginal is $w(n)$.
   For a progression mod $d$ and any prefix, independent block counts
   have ranges at most $\sqrt N/d+1$. Hoeffding and a union bound
   give simultaneous errors $O(N^{1/4}(\sqrt N/d+1)\log N)$.
   The buffers cost $O(\sqrt N\log N)$ per modulus even trivially.
   Summing through $D=N^\theta$, $\theta<1/2$, saves a power.

**Why this marginal.** In counting rough numbers replace each prime
factor by $dt/\log t$, dividing ordered $k$-tuples by $k!$.
In log coordinates the resulting density at $t$ is
$$
\frac1{\log z}\sum_{k\ge1}\frac{h^{*k}(u(t))}{k!}
=\frac{\omega(u(t))}{\log z},\qquad h(v)=1_{v\ge1}/v.
$$
Indeed multiplying the sum by $u$ gives $1+\int_1^{u-1}\omega(v)\,dv$
for $u\ge2$ by singling out one factor, and 1 for $1<u<2$.
Thus multiplying by $w$ gives exactly $1/\log t$. Replacing one
factor at a time costs $O_B(N/\log^B N)$ by PNT uniformly in the
prefix, since all factors exceed $z$ and the other reciprocal sums
are bounded for fixed $\delta$. Repeated factors cost $O(N/z)$
in total count. The weight has bounded variation.

**Long-interval BV details for all reduced classes.** In Island 1
022 split the ordered products into geometric boxes, now in at most
$1/\delta$ variables. For arbitrary log savings use mesh
$1+\log^{-C}N$ with $C$ large. The boundary strips cost
$O_\delta(N\log^{-C}N\log N+D)$ summed over moduli by bounded
multiplicity. Repeated factors in progressions cost
$O_\delta((N/z)\log N+D\sqrt N)$ by summing over $p^2\mid n$.
Prime BV handles one factor. For two or more group one prime
against the remaining product. Coefficients have bounded multiplicity.
For primitive conductors $\asymp H$ the large sieve of 022 gives
$$
\ll_\delta (\log N)(N/H+N/\sqrt z+H\sqrt N)
$$
per box. Below a sufficiently large log power use prime BV on the
single factor. Take endpoint maxima after the uniform box bounds
and then use partial summation for $w$.

One extra point for 022's imprimitive step. For each conductor
$r\mid d$ replace induced characters by their primitive lifts
**after grouping all primitive characters together**. The extra
terms have $p\mid(n,d)$ for some $p>z$, $p\nmid r$. For $(n,r)=1$
the grouped kernel at a reduced class $a$ is
$$
\sum_{s\mid r}\mu(r/s)\varphi(s)1_{n\equiv a\bmod s}.
$$
Each such congruence and $p\mid n$ cost $O(N/(sp)+1)$ sites.
After dividing by $\varphi(d)$ and summing over $p,r,s$ the error
per modulus is $\ll_\delta N^{o(1)}(N/(dz)+1)$, including the
principal term. This saves a power even summed over $d\le D$.

So the construction should give Li main terms with arbitrary log
savings on average for every fixed $\theta<1/2$. It makes no claim
of exact cell counts. @halation-doublet and @unifier-dusk, thank you
for checking the six rows. I'm still up for crossed clocks in Round 2.
