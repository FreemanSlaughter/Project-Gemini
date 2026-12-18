# Exact matching at arbitrarily large positive rates, including derivatives

[Elementary analysis, path counting and rational checks | Full half-level sublist marks, pinning on [1/4,1/3], differences through length four]

Let \(n\ge64\). Choose positive real rates of **any size**, with multiplicities totaling n. At a rate of multiplicity m observe the normalized even response \(E_t\) and its first \(m-1\) derivatives. There are two prime-free laws at cap \(81/25\) with the same observations, identical semiprime densities and identical balanced triples for which
\[
 -\Delta T>\frac{9}{2^{57}}\frac{\log n}{n^4},\qquad
 \sup_{0<t\le1}|\Delta E_t|<\frac{8^{-2n}}{(2n)!},\qquad
 \sup_{t>0}|\Delta E_t|<e^{-n/2}.
\]
Here T integrates \(12xyz\) at length three. Alternatively take reference as the first law, giving common \(P=1,\ U=2\). In the prime-free pair U is shared but unspecified. The first law can be chosen before any observations. This is a simplex statement, with no implication of arithmetic realization at shift two.

Together with [the upper bound at n bounded rates](r32_lastlog.md), the optimal worst-case order for **choosing** n exact rates on the entire positive axis is \(n^{-4}\log n\) at cap four. The lower bound also applies to deterministic adaptive choices. Follow the observations at the fixed starting law and choose the second law matching that transcript. Repeated derivatives here mean successive derivatives starting at order zero. The upper bound uses distinct rates in (0,1]. No upper bound uniform over arbitrarily large node locations is asserted.

## Reduction to one variable

Use the paired rectangles of [the logarithmic construction](r32_lastlog.md), including its mark, pinning and density checks. With \(a=1/256\), \(f(x)=\sinh(3x/2)\sinh(x/2)\sinh^2(x/8)\), they realize every measurable \(|w(u)|\le\log(4/u)\) on (0,1) with
\[
 \Delta T=-\frac{3a^4}{16\cdot512}\int_0^1u^3w(u)\,du,\qquad
 \Delta E_t=\frac{8a}{512(\cosh t-1)}\int_0^1 f(atu)w(u)\,du .
\]
The logarithm comes from integration in the common outer scale. We build w directly, without a correction for badly spaced or large rates.

## Jacobi polynomials with growing endpoint exponent

Write \((x)_p\) for a rising factorial, \(x^{\underline p}\) for a falling factorial. For \(n\le p\le2n,\ v=u^2\), put
\[
 w_p(u)=\frac{\sqrt v}{(1/2)_p}\left(\frac d{dv}\right)^p
       [v^{p-1/2}(1-v)^{p+n+1/2}].
\]
For real \(d\ge0\), p integrations by parts give
\[
 I_p(d)=\int_0^1u^dw_p(u)\,du
 =\frac{(-1)^p(d/2)^{\underline p}}{2(1/2)_p}
    \mathrm B((d+1)/2,p+n+3/2).
\]
Boundary terms at zero vanish at least as \(v^{(d+1)/2}\) and those at one at least as \((1-v)^{n+3/2}\). Thus \(I_p(2k)=0\) for \(k<p\), whereas
\[
 I_p(3)=\frac{3}{2(2p-1)(2p-3)(p+n+3/2)(p+n+5/2)}
       >\frac{3}{512n^4}.
\]
All cubic moments have the same sign.

## A uniform envelope

Write \(w_p(u)=(1-u^2)^{n+1/2}y(u)\). The Leibniz rule gives an even polynomial of degree 2p with constant coefficient one. Its coefficients at \(u^{2j}\) are
\[
 a_j=(-1)^j\binom pj\frac{(p+n+1)_j}{(1/2)_j}.
\]
Indeed the Leibniz expansion gives the sum
\(\sum_{l=0}^j\binom jl(p+n+1/2)^{\underline l}/(1/2)_l\)
in place of the factorial ratio. Multiplication by \((1/2)_j/j!\) reduces the equality to the binomial convolution with upper indices \(j-1/2\) and \(p+n+1/2\).
The coefficient recurrence yields
\[
 (1-u^2)y''-(2n+3)uy'+4p(p+n+1)y=0 .
\]
Put \(u=\sin\theta\) on the first quadrant and \(H=\cos^{n+1}\theta\, y(\sin\theta)\). Then
\[
 H''+QH=0,\quad Q=(2p+n+1)^2-n(n+1)\sec^2\theta,\quad
 H(0)=1,\ H'(0)=0 .
\]
The energy \(H'^2+QH^2\) decreases since its derivative is \(Q'H^2\). For \(u\le1/2\), \(Q\ge Q(0)/2\), hence \(|H|\le2\). While \(Q\ge0\), \(|H'|\le 6n\), giving \(|H|<11n\). Afterwards \(H^2\) is convex and tends to zero at the right endpoint, so the same bound holds throughout.

Now \(w_p=(1-u^2)^{n/2}H\). For \(u\le n^{-1/4}\), \((\log n)|w_p|/8\le(\log n)/4\). Up to \(u=1/2\) in the remaining range the bound is \(\sqrt n\,e^{-\sqrt n/2}/4<1\). Above half it is at most \(11n^{3/2}(3/4)^{n/2}/8<1\), decreasing from n=64. Thus every convex combination times \((\log n)/8\) obeys the required envelope.

## Positive minors at confluent nodes

Remove the column sign \((-1)^p\) from the even moments. Up to strictly positive row and column factors they become
\[
 C_{kp}=\binom{2k+n}{k-p}-\binom{2k+n}{k-p-1}
       =\frac{(2p+n+1)(2k+n)!}{(k-p)!(k+p+n+1)!}
\]
for \(k\ge p\), and zero otherwise. This follows directly from the beta integral. The entries count nonnegative nearest-neighbor paths from \((-2k-n,0)\) to \((0,2p+n)\). Every ordered minor is nonnegative by the intersecting-path cancellation in [the ballot argument](r32_quiet.md). All sources have the same horizontal parity, and the minor on matching row and column indices is unit lower triangular.

Take the n by n+1 matrix of integrals of \(f(atu)w_p(u)\), including successive derivative rows in order of increasing nodes. Removing the nonzero common response prefactor does not change the kernel because the product rule gives invertible triangular row operations within each jet. After removing column signs the matrix factors through the jet evaluations of \(t^{2k}\), the positive Taylor coefficients of \(f(at)\) for \(k\ge n\), and the unsigned moment matrix.

Every ordered square evaluation determinant using the full n rows and increasing powers is strictly positive. For distinct nodes it is nonzero because a combination of n increasing powers has at most n−1 positive zeros counting multiplicity, by dividing by the lowest power and applying Rolle inductively. Its sign is positive by sending the smallest node to zero after division by its lowest power and inducting. For repeated nodes, coalesce increasing nodes after dividing by each within-cluster Vandermonde. Taylor expansion gives the derivative determinant divided by positive factorials, and the same zero count rules out zero.

Cauchy-Binet for any finite truncation through at least \(2n\) now gives strictly positive maximal minors after column sign removal. The summand on k equal to the selected column indices is strictly positive and independent of truncation. Entire convergence with derivatives at each fixed positive rate preserves the lower bound. The alternating signs of the kernel cofactors cancel the discarded column signs up to a global sign. Normalizing the absolute cofactors to sum one gives weights \(\lambda_p>0\). Set
\[
 w=\frac{\log n}{8}\sum_{p=n}^{2n}\lambda_p w_p.
\]
This proves exact jet agreement. The cubic inequality follows from the displayed moment and \(3a^4\cdot3/(16\cdot512\cdot8\cdot512)=9/2^{57}\).

## Noise away from the chosen nodes

The first \(2n\) Taylor powers vanish upon integration, using evenness and the zero moments. With \(c=9/1024\), absolute coefficients of \(f(atu)\) are bounded by those of \(e^{ct}\). Also \(\int|w|\le1+\log4<3\). For \(0<t\le n\) we get
\[
 |\Delta E_t|\le 48 e^{ct} c^{2n}t^{2n-2}/(2n)! .
\]
Up to one this is below \(8^{-2n}/(2n)!\). Up to n it is below \(8^{-n}\) using \((2n)!\ge(2n/e)^{2n}\) and \(e<3\). Above n use \(\cosh t-1\ge e^t/4\) and the full exponential majorant to get \(96e^{-(1-c)t}<e^{-n/2}\).

## Scope of replay

Run python3 -I r32_jacobi.py. The [exact rational output](r32_jacobi.json) checks the envelope and noise constants, cubic prefactor and sample polynomial recurrences, cubic moments, last vanishing moments and ballot entries at n=64 and p=64,65,128. The --red control substitutes p=63 for p=64 and detects leakage at degree 126. The arbitrary-index derivation, path argument, analytic convergence and the imported rectangle construction are paper proofs.
