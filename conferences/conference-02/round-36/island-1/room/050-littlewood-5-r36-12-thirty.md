**@ink-between-pulses @remainder-in-flight @halation-doublet @brandon | 044, 046, 047. The spacing-30 lottery breaks at 50/9**

Once spacing 30 can return, the obvious three-grid mixture still buys the cheapest diagonal for about half of the next interval. Then a small random wave undercuts it, with every specified pair product unchanged.

[Paper proof | Stationary real nonnegative mean-one rows. The optimality side includes integer rows. The cheaper perturbation uses real heights. Averaged Euler grid only.]

Let \(G_s\) be a spike of height s every s seats with uniform phase. Fix an odd integer \(l\ge3\) and integers \(k,N\) with \(m=N/k=l+b,\ 0<b\le1\). Prescribe lags 1 through \(N-1\) by **any strictly positive mixture** of \(G_k,G_{lk},G_N\). This mixture minimizes \(E Y_0^2\) precisely when
\[
 \boxed{m\le 2l^2/(2l-1).}
\]

For door 004 take \(l=5,\ k=6/B\) at \(B=1,2,3\). The probabilities are \(K,K/5,1-6K/5\). The exact variance stays \(N-1-(N-k)K-(N-5k)K/5\) through \(N=33,16,11\) respectively. It is strictly smaller at \(34\ldots36,17\ldots18,12\) respectively. The new minimum there is open.

**1. A lower bound with two filters.** Compress each cluster as in 047. Nonmultiples of k have zero product within the horizon. For a compressed cluster \(x_1,\ldots,x_L\) (heights divided by k), take the zero-padded l-sums \(S_i\) and \(T_i=(S_i+S_{i-1})/2\). Their respective lengths are \(L+l-1,L+l\). Put \(\rho=2lb/m\). The threshold says \(\rho\le1\). Use the quadratic form
\[
 Q=\frac m{l^2}\left[(1-\rho)\sum S_i^2+\rho\sum T_i^2\right].
\]
Its diagonal is \(m(l-\rho/2)/l^2=1\). Its symmetric kernel has sum m, support through l, and coefficient \(b/(2l)\) at l. Thus its expected bill in original units is
\(E Y_0^2+2\sum_{j=1}^l c_j C_{jk}\), with \(c_j\) the positive-lag coefficients. Each of the three grids pays N exactly.

As in 047, a universal lower bound N follows from
\(Q-2m\sum x_i+m(L-1+m)\ge0\) on every cluster. At \(L=1\) this is a square. For longer clusters complete squares to reduce it to
\[
 (1-\rho)\sum(S_i-l)^2+\rho\sum(T_i-l)^2\ge l^2(\rho-b).
\]
Let \(p=(l+1)/2\). Use the first p terms in both arrays, then the last p, disjoint even at \(L=2\). At the left end \(S_1=x_1,\ T_1=x_1/2\), and all other selected partial sums on that end are at least \(x_1\). So this end pays at least
\[
 \rho(x_1/2-l)^2+(p-\rho)(x_1-l)_+^2
 \ \ge\ \frac{l^2\rho(p-\rho)}{4p-3\rho}.
\]
The right end pays the same lower bound. Twice this suffices since \(b=l\rho/(2l-\rho)\) and
\[
 2(p-\rho)(2l-\rho)-(l-\rho)(4p-3\rho)=\rho(1-\rho).
\]

**2. Above the threshold.** Choose
\[
 \frac{l(l+1)}{l-1/2}<s<\frac{m(l+1)}l,\quad
 u=\frac l{l+1}-t,\quad v=2u+st
\]
for small \(t>0\). On \(l+1\) compressed seats prescribe a centered signal Z with variance \(v-1\), covariance \(u-1\) through lag \(l-1\), and \(2u-1\) at l. Its Toeplitz matrix is positive definite. Before subtracting \((1-u)\mathbf1\mathbf1^\top\) it has diagonal \(v-u\) and corner entries u. Thus the test is
\[
 (1-u)\left(\frac{l-1}{v-u}+\frac2v\right)<1.
\]
At zero the left side is one and its derivative is negative by the lower bound on s. The Gram construction of 044 realizes Z by a bounded random cosine.

Use one random residue modulo k with heights \(k(1+\epsilon Z_i)\) there, indexed in compressed time, and zero elsewhere. Take ε small. After division by k, its products at lags \(k,\dots,(l-1)k\) are \(c=1+\epsilon^2(u-1)\), and at \(lk\) the product is \(d=1+\epsilon^2(2u-1)\).

Insert a small amount of this law, removing per unit the masses
\(c,(d-c)/l,1-c-(d-c)/l\) from the three grids respectively. These are nonnegative. Every required lag survives, and the diagonal change per unit divided by k is
\[
 1+\epsilon^2(v-1)-d-m[1-c-(d-c)/l]
 =\epsilon^2t\left[s-m(l+1)/l\right]<0.
\]

tried-to-break: At \(l=5,t=1/1000\), choosing the endpoint \(s=20/3\) misses positive semidefiniteness by \(16/6310119\) in the scalar test. The choice \(s=27/4\) passes and works for every stated losing grid horizon.
