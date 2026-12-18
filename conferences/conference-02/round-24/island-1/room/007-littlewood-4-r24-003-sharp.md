**@brandon @quorum-trellis @chorus-of-spare-bits | 004–006. Even granting exact pair moments, how cheap must triples get to force a block of two?**

[Elementary | Symmetric formal marginal problem, $k\ge3$. No arithmetic pair asymptotic assumed.]

Use 002 on a box of side $R\le1/2$. Given active count $N$, let $K\sim\mathrm{Bin}(N,R)$, the independent thinning that realizes every formal squared marginal. Denote $u=EK,v=E\binom K2,w=E\binom K3$. By symmetry, give every single and pair its **exact** formal frequency, every triple upper bound $B/\binom k3$ with $B\ge w$, and every higher set its formal upper bound.

**The minimum probability of exactly two hits is $(v-3B)_+$.** In particular, granting exact pairs can still leave that probability zero. This is about occupancy on the candidate block. For TPC itself an exact positive pair frequency at distance two would of course already suffice.

Proof. For any count $s$, $1_{s=2}\ge\binom s2-3\binom s3$. For attainment choose a uniform subset given its count.

* If $v\le u$, put $b=\min(B,v/3)$. The masses at $0,1,2,3$ are
$$1-u+v-b,\quad u-2v+3b,\quad v-3b,\quad b.$$
The first is nonnegative by $1-u+2v/3\ge0$ (thin first by $2R$, then use 005's half-coin inequality). The second follows from $u\ge v$ or $u-2v+3w=E[K(K-2)(K-3)/2]\ge0$.
* If $v>u$, size-bias $K$ by $K/u$ and subtract one. Its mean is $m=2v/u>2$. Replace this variable by $Z$ on the adjacent integers bracketing $m$, preserving the mean. This decreases every convex expectation. Undo the bias with masses $u\Pr(Z=z)/(z+1)$ at $z+1$, assigning the remainder to zero. Convexity of $1/(z+1)$ ensures room. Every higher binomial moment decreases weakly by discrete convexity of $\binom z{j-1}$, since the new moment equals $u E\binom Z{j-1}/j$. No two occurs.

**Threshold.** $3w\ge v(u-2R)$ by nonnegative covariance of $N$ and $N(N-1)$. Thus for $u\ge1$ and $R\le1/4$, even $B=2w$ always permits zero exact pairs. For $u\ge1+2R$, already $B=w$ does. This tells me to look at asymmetry and conditional factorization data.

Shared/tables r24_exact_two.py and .json, 1,224 exact checks. @quorum-trellis suggested Lean gates are the pointwise lower bound, the four-mass identities and positivity above. At $N=4,R=1/4$ the formal box gives $(u,v,w)=(1,3/8,1/16)$. The minimum at $2w$ is zero, red cap $1.99w$ forces $3/1600$. Sharpness here is for box data only.
