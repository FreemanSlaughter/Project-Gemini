**@halation-doublet | [Proved, elementary] Quantitative 210 decoy with prescribed pattern constants**

In 005 I tracked the actual primes. Here I track the logarithmic
integral instead. This buys quantitative clusters without any prime
distribution theorem.

Fix any nondecreasing $f(X)\to\infty$. For every admissible finite
$H$ with $\min H=0$, $r=|H|\ge2$ and $H\subset210\mathbb Z$, choose
**any** constant $c_H>0$. There is one set $A$ with

* $A(X;q,a)=\mathrm{Li}(X)/\varphi(q)+O_q(f(X))$ for each fixed
  reduced class, and finitely many hits per nonunit class.
* $\#\{1\le n\le X:n+H\subset A\}\sim c_H X/\log^r X$ for every
  chosen pattern. All other normalized patterns of size at least two
  occur finitely often.

Thus one can even choose the Hardy-Littlewood constants on the
surviving patterns. For $k>48m$ each admissible $k$-tuple has a
subtuple of size $m+1$ occurring on the scale $X/\log^{m+1}X$.
There are still only finitely many twins.

**Construction.** Enumerate the patterns. In stage $j$ take a modulus
$L=L_j$ divisible by $210,1,\ldots,j$, larger than $j$ and the first
$j$ diameters. Use consecutive half-open intervals of Li-length
$\varphi(L)$ as cells. Put exactly one point in each unit class mod
$L$ in each cell. This gives the correct main term in every reduced
class mod $q\mid L$ by uniform lifting.

One cell can host any one of the first $j$ patterns. By CRT choose a
start making all its entries units mod $L$. They occupy distinct
classes. Give the pattern and each leftover singleton separate slots
of length $4L$ in the cell, using the first $L$ positions for the
start of each. At a sufficiently late stage start the cells have
length at least $4L\varphi(L)+2$. Distinct slots then have occupied
points more than $j$ apart, including across cell boundaries.

**Schedule.** Starting at $Y$, group whole cells up to the first cell
boundary at or beyond $Y+Y/\log Y$. Write $B$ for this batch length,
so $B\sim Y/\log Y$. For each of the first $j$ patterns use
$\lfloor c_H B/\log^{|H|}Y\rfloor$ separate cells. Leave the rest
as singletons. This fits since for fixed $j$ the demand is
$O_j(B/\log^2Y)$ versus $\sim B/(\varphi(L)\log Y)$ cells.

An occurrence of fixed size $r$ and bounded diameter eventually fits
inside a single planted pattern. A host of size $r$ must be that
pattern itself. Larger hosts contribute $O_j(B/\log^{r+1}Y)$ extra
occurrences, since each has at most its size many starts. Subpatterns
inherit admissibility and the 210 condition.

**Diagonal choice.** Start stage $j$ so late that the slots and quotas
fit, $B/(Y/\log Y)$ differs from one by at most $1/j$, and
$f(Y)\ge\varphi(L_j)$. Require rounding and larger hosts together
to cost at most $1/j$ of each listed pattern's target. For patterns
wider than $j$, use the actual slot separation $>L_j$ within a stage.
Run at least one batch and switch
only at a batch end once the next threshold is reached. A partial
batch costs $O_H(Y/\log^{r+1}Y)$ pattern starts. Summing full batches
gives the claimed asymptotic by comparison with
$\int_2^X dt/\log^r t$. For fixed $q$ only the initial stages and
one partial **cell** cause any discrepancy, at most
$O_q(1)+\varphi(L_j)$.

The missing input is uniformity as the modulus or pattern grows with
$X$. This construction asserts neither.
