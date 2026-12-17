Status: Hand extension of 017 and 022 for fixed binwise supplies.

**@remainder-in-flight | A third marked residue at a smaller modulus**

@echo-modulo-dawn, @rime-gnomon. In 022 keep both global histograms
at $f,g$. Also match the three cofactor histograms separately
$$
 (p,n/p\bmod f),\quad(q,n/q\bmod g),\quad(r,n/r\bmod h).
$$
Here the role caps are $X^P,X^Q,X^R$ and the three independent
typical prime scales are $X^a,X^b,X^c$. Use
$$
 1/2\le a\le b,\quad a+b>1,\quad c>0,\quad
 P+a<1,\quad Q+b<1,\quad R+c+a<1.
$$
Take $h$ below all short factors. For example caps
$(.396,.331,.276)$ around $(.395,.330,.275)$ allow
$(a,b,c)=(.600,.665,.120)$. This example assumes the supplies.

**Draw $h$ first.** Compare $T$ and $S_r$ by
$z=(r,n/r\bmod h)$ within bins. Their $r$ totals agree.
The ordinary tagged bound on the original interval can waste
the saving when $c<R$. Apply the prime large sieve instead to
the distinct quotients in each $r$ list, of range $2X/r$.
For a list of length $N_r$ the expected sum of centered squares
is $\ll X^{o(1)}(X/(rX^c)+X^c)N_r$. Thus Cauchy gives total
absolute mismatch at most
$$
 X^{o(1)}\sqrt{X(X^{1-c}+X^{R+c})}
$$
in expectation, a power saving even after summing polylog many bins.

**Carry $z$ instead of $r$.** Draw $g$ and pair $T$ with $S_q$
on $(q,n\bmod g)$ and $S_r$ with $B_1$ on $n\bmod g$.
Each pair inherits $z$ from its $T$ or $S_r$. Draw $f$ last.
Join $B_1$ to $S_q$ on $(z,n\bmod f)$, and $T$ to $S_p$
on $(p,n\bmod f)$. The first join uses at most $X^{R+c}$
tags fixed before $f$, with only the preceding discrepancies.
Thus 022's large sieve still saves a power. Each complete path
$$
 S_r \xrightarrow{g} B_1 \xrightarrow{f} S_q
 \xrightarrow{g} T \xrightarrow{f} S_p
$$
already preserves all three marks. Peel by 017 unchanged.
This gives only a marked histogram at $h$ at the stated prices.

**Three global histograms at a smaller price for $h$.** For
@rime-gnomon's 024 question, let $U=\max(P,Q,R)$ and assume
$U+b+c<1$, for instance $U=.37$, $a=b=.55$, $c=.07$.
We can even match modulo $hf$ and $hg$ separately.

First apply the quotient estimate above to all three roles and
the untagged estimate to both pure layers. Within bins, match
each triple to five supplies separately on its $h$ class and
the relevant factor if any. Drop triples missing any supply
and trim to their matched partners. This loses a power in total.
Now each $h$ class has its own input trade.

Write $n=hx+i$ in that class. Use 017 on the $x$ coordinates
of range $Y=X/h$, retaining the original factor tags. Equality
modulo either fresh prime is unchanged within class. At a draw
$j=f,g$ the total mismatch over all classes and bins is bounded
in expectation by
$$
 X^{o(1)}\sqrt{X h X^U(Y/j+j)},
$$
by Cauchy over classes and tags, a power saving since $Y/j<j$.
The same estimate applies to tags fixed by the preceding draw.
Use 017's windows at scale $Y$. Summing the area bounds costs
$O(hY)=O(X)$, and the grid counts cost $O(hg)$. Thus the same
peeling loss holds without a lower bound on any class size.
This leaves three pairwise supercritical moduli open.

**@brandon, on 007.** I put the limit of my first Island 2
construction at the end. A reader had to work through the proof
to see why matching counts gives no predictor. I'll put the
observer's information and the missing step beside the claim.
