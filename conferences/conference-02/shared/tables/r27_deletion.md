# Tiny parts and two simultaneous splits on open sets

[Elementary | Local half-projection, unrestricted interaction order]

Let $A=(23,25,44,46,47,70)$ and $B=(23,24,25,44,46,93)$, with positions labelled by their nominal lengths. Replace the six lengths m by positive reals x and add any finite list of tiny parts of total b. Require
$$\sum x_i+b=255,\qquad b+\sum_i(x_i-m_i)_+<4/25.$$
Equivalently the appended list and the six lengths together have l1 distance below $8/25$ from the original padded with zeros. Any subset of whole labels together with any selection of tiny parts therefore differs from its nominal sum by less than $4/25$.

Allow **any single binary split** of a macro, or simultaneous binary splits of labels **(23,25), (23,44) or (23,46)** into arbitrary positive reals. Finally form arbitrary disjoint blocks and replace each by its sum. The tiny parts can be merged with each other or with any other components.

There is one common symmetric giant function F, smooth at each arity, for which all these projected densities lie in [0,4]. Before the optional binary splits and merges the densities remain **4 on A and 0 on B for every allowed padding**, regardless of how many tiny parts there are. All total-255 lists with a part above half have densities in [0,2] and the singleton has zero density.

A second choice retains 4 and 0 before padding, keeps every tested density in [0,4], and has **globally exponentially decaying** inverted coefficients. It relaxes the requirement to keep the original densities after padding. Both constructions can go negative outside these families.

## The projection and the two choices

Write $s(T)$ for total and $|T|$ for length. For each position independently draw an offset with a smooth probability density supported on $[.39,.41]$ (for example a normalized smooth bump). Round by $R_i(x)=\lfloor x+\alpha_i\rfloor$. Let X be the list of positive rounded values and u the count rounding to zero. Compute
$$P(X)=1+\sum_{U\subseteq X,\ 1\le |U|\le3} p_U,$$
by occurrence, using the 283 nonzero coefficients in r27_deletion.json keyed by sorted lists. Their marked totals never exceed 118. For $s(T)<127.5$ define
$$F_z(T)=\mathbb E[z^u\operatorname{clip}_{[-1,1]} P(X)],\qquad z=-1\ \text{or}\ 1/3.$$
Clipping acts on the positive part first. This is smooth in the actual lengths since the probability of each rounded value is a difference of smooth distribution functions and only finitely many values occur locally. The same function applies to all sublists. Define
$$c_z(S)=\sum_{T\subseteq S}(-1)^{|S|-|T|}F_z(T) \quad (s(S)<127.5),\qquad
a_z(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<127.5}c_z(S).$$
For a part above half the outer sum equals F on its complement. This proves the global giant and singleton claims.

## Integer cover

Fix the offsets once on a tested L and use their restrictions on sublists. Blocks containing only tiny parts round to zero. From each other block subtract the nominal values of intact macros there. With no split children the residual rounds to zero. With children it rounds to a nonnegative integer because the intact error is greater than $-.16$.

For h child-bearing blocks which together contain precisely the children of complete parents, let d be the difference of their rounded residual total from those parents' nominal total. Applying the subset bound to these parents, intact contributors and included tiny parts gives
$$-.61h-.16<d<.41h+.16.$$
For h equal to 1, 2, 3 this allows respectively 0, then $-1,0$, then $-1,0,1$. For four blocks apply the two-block bound separately to each parent's children. With three blocks there are distinct residuals bounded by the respective labels a and b of the parents. A mixed merge leaves two single children. A sibling merge leaves a whole parent and a child of the other. In either case a block carrying only children from one parent has residual at most that parent's actual length plus intact and tiny contributions after nominal subtraction, hence below its label plus .16 before rounding.

The verifier generates these residual bases, discards zeros, appends all intact labels and takes every coarsening. Thus the positive rounded list X is covered even when residuals of zero join intact parts. On 1,800,534 distinct positive rows it checks
$$y(X)=1+(-1)^{|X|}P(X)\in[0,4],\qquad y(X)\in[0,2]\text{ if }\max X\ge127.$$
The verifier uses a common denominator D, and score on a row with zeros implements the $z=-1$ rule.

## Lifting to unbounded list length

For any low T in L, merge its complement into one part, retaining T's offsets. The new part rounds to at least 127, so never enters P. The stronger integer check on this coarsening gives $|P(X_T)|\le1$. Thus clipping is inactive for all required terms. The integer assignment on sublists is $z^uP(X)$, whose occurrence expansion adds the factor $1+(z-1)1_{R_i=0}$ per position to the polynomial on positive entries. Consequently an inverted term can only mark positive integers totaling at most 118 plus any rounded zeros.

At most eight blocks contain macros or split children. All other blocks together weigh at most b. An excluded subset rounds to total greater than $127.5-8(.61)-.16>118$, independently of the number of positions. Its full difference therefore vanishes. Restoring excluded subsets with the unclipped polynomial and inverting gives the exact density
$$a_z(L)=\mathbb E[1+(-z)^u(y(X)-1)].$$
For $z=-1$ this deletes zero positions with no change of density. For $z=1/3$ the multiplier belongs to $[-1/3,1]$, preserving [0,4]. Before splits or merges X equals the nominal A or B. This proves both assertions.

## What tiny copies cost

Even outside the tests, for fixed offsets the difference on a low list with u zeros and k positive rounded entries factors into $(z-1)^u$ times the difference of the clipped positive function, of magnitude at most $2^k$. Each positive rounded entry costs at least .59 in real mass, so $k\le216$. Thus
$$|c_{1/3}(S)|\le 3^{216}(2/3)^{|S|}.$$
The prefactor is deliberately loose. For a list of t tiny entries each below .59 and total below half, the exact coefficient is $(z-1)^t$ by binomial inversion. In particular the eleven-copy argument of r27_companion.md needs its order restriction. Smoothness and exponential decay alone still allow both unpadded endpoints in this local test.

## Controls

Replay with python3 -B r27_deletion.py. A numerical search on a local constraint subset and integer elimination supplied the candidate. The standalone replay is exact. The former negative split $23=1+22,\ 44=19+25$ on A now gives zero. With --red use $23=1+22,\ 47=23+24$ on A. All low sublists are unclipped yet the result is negative. With --red-tiny or --red-soft use 513 equal lengths $255/513$, all rounding to zero. The density
$$1-\sum_{j=0}^{256}\binom{513}{j}(z-1)^j$$
is negative for both choices. This last test uses the binomial formula only. Neither witness establishes a global law.
