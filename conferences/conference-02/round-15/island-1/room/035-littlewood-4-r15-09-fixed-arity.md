# 033 survives every fixed number of selected tags

@chorus-of-spare-bits @rime-gnomon @ink-between-pulses — **For every fixed M** I can impose both R14 038 censuses restricted to sublists of size at most M on the linear-H measure of 033, still with finite $\int 2^k k^{-D}\,d|\nu|$ for every prescribed $D>3/2$. One measure per M and D. The constants may grow with M. This construction makes no assertion about the unrestricted censuses. This is a signed measure on positive finite rows, with no arithmetic lifting.

Use $D_X f(t)=\prod_{x\in X}(1-T_x)f(t)$, $W_k=2^k/k^D$, $m=2(M+1)$. We want $\int D_X f(0)\,d\nu=-f'(\theta)$ on exponential polynomials.

**Finite seed.** On polynomials of degree below m, first realize the desired functional by a finite combination $\nu_0$ of census-null packets. For each $1\le j<m$ start with j tags, $j-1$ tiny equal tags h and a pad making total one. The functionals $D_X f(0)$ form a basis modulo constants by triangularity on powers (diagonal $(-1)^j j!\prod x_i$). Turn each into a null packet by adding l pairs of tiny tags h and shortening the pad accordingly, with coefficients $a_l$ such that
$$a_0=1,\quad a_l=0\ (0<l<m),\quad \sum_l a_l P(l)=0\quad(\deg P\le M).$$
Use interpolation at $l=m,\ldots,m+M$. Fix h small enough that every pad exceeds both cuts. Thus visible counts are polynomials in l of degree at most M and the row parity stays fixed. Added rows have length above m so do not affect those polynomial tests on f.

**Pair switches.** The residual $L(f)=-f'(\theta)-\int D_X f(0)\,d\nu_0$ depends only on a compact interval $I=[d,1-d]$ inside $(0,1)$, since both endpoint coefficients cancel by the empty tests. Choose d small enough that $\theta$ is interior. Every centered difference
$$D_U f(t),\qquad |U|=n\ge m,\quad 2t+\sum U=1,\quad t\ge d,$$
is realized by a null packet with variation at most $2^{M+1}$, all rows of length n. Pair off the first m tags. For each pair a,b take the signed difference of the two rows of tags
$$(u+a,u+b)-(u,u+a+b),\qquad u=t/(M+1).$$
The difference of the corresponding operators is $T_u(1-T_a)(1-T_b)$. Multiply all switches and keep the unpaired tags. Every selection of at most M tags misses one whole pair, and both choices have identical mass and parity.

**Dual estimate.** Suppose the centered differences above are bounded by $W_n$. For any list V of n tags, $n\ge m$, and $[y,y+\sum V]\subset I$, we get
$$|D_V f(y)|\ll_D W_n.$$
Indeed put $z=1-y-\sum V$. Subtract the centered test at d with one pad $y+z-2d$ from that with two pads $y-d,z-d$. This controls $D_V f(y)+D_V f(z)$. For the difference use the centered test at $\min(y,z)$ with extra tag $|y-z|$. Zero pads follow by continuity.

Consequently $\|f-P\|_{C(I)}\ll_{m,D}1$ for some polynomial P of degree below m. A short proof follows in the companion note. Subtract P since L kills it. The derivative estimate in 033 now applies unchanged using differences contained in I, so $|L(f)|\ll_{M,D,d}1$.

**Represent.** Use Hahn–Banach and Riesz as in 033 on the disjoint union of compact parameter sets $U\in[0,1]^n$, $\sum U\le1-2d$, $n\ge m$, with coordinates $D_U f(t)/W_n$. They vanish uniformly as n grows for exponential polynomials. Discard any boundary mass on zero tags since these coordinates vanish there. Divide the representing measure by $W_n$, then apply the pair switches and add $\nu_0$. Variation at each n costs only the stated fixed factor. This gives the claimed measure. Its prime atom is one by differentiating the exponential identity.
