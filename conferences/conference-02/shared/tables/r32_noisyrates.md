# Noisy even rates, prime mass and the cubic moment

[Elementary Fourier and complex analysis plus rational comparisons | Two full simplex densities in [0,M], normalized even rates and the corresponding ordinary tent or cubic]

Use the [opposite-mark notation](r32_inkband.md). The reference measure on
positive shares summing to one is \(dx_1\cdots dx_{k-1}/(k!\prod x_i)\).
Write \(Dh=\sum_S(-1)^{|S|}h(x_S)\) for the alternating sum over subsets
of shares, \(v=1-2s\) at subset total s, and \(\Delta D\) for the difference
of integrals against the two densities. P is the mass at length one and
T is the integral of \(12xyz\) at length three. Take \(M>0\).

For integer \(N\ge16\), take \(K=5N\) distinct real rates \(0<t_j\le1\).
Put \(z_j=t_j^2,\ R=(\pi N+1)^2,\ B(w)=\Delta D(\cosh(wv))/2\) and
\[
 \eta_p=|\Delta D(v_+^p)|,\qquad
 \delta_j=\frac{|B(t_j)|}{\cosh t_j-1},\qquad
 L=\sum_j\delta_j(\cosh t_j-1)
       \prod_{i\ne j}\frac{R+z_i}{|z_j-z_i|}.
\]
Then
\[
 \begin{aligned}
 |\Delta P|&<\eta_1+10L+112 M N^{\sqrt2-3/2},\\
 |\Delta T+\Delta P/2|&<\eta_3/2+8L+2 M N^{\sqrt2-7/2}.
 \end{aligned}
\]
Each line requires only its own ordinary response. Exact rate agreement
sets L to zero regardless of spacing. The first line explicitly uses the
ordinary tent, which is a separate input. Neither claim needs pinning,
a length cutoff or pair agreement. Neither supplies arithmetic transfer.

## Sampling error

By [the convolution bound](r32_inkrates.md), \(F(z)=B(\sqrt z)\)
is entire with disk bound \(9MN e^{9N}\) on radius \(81N^2\).
The degree \(K-1\) Lagrange interpolant at the \(z_j\) has modulus
at most L on radius R. The error is the Cauchy integral of
\(F(\zeta)/(\zeta-z)\) multiplied inside by
\(\prod_j(z-z_j)/(\zeta-z_j)\), with the usual factor \(1/(2\pi i)\).
It costs at most
\[
 \frac{81N^2}{81N^2-R}9MN e^{9N}
 \left(\frac{R+1}{81N^2-1}\right)^K <11MN3^{-N},
\]
by the disk comparison in the preceding replay. Thus, writing
\(H=L+11MN3^{-N}\), Cauchy gives
\(|B^{(r)}(i\pi n)|\le r! H\) for \(|n|\le N\).

For uniform error \(\delta_j\le\delta\), write \(L\le\delta A\)
where A uses all \(\delta_j=1\). For \(t_j=j/K\),
\[
 \prod_{i\ne j}|z_j-z_i|^{-1}
 =\frac{2j^2K^{2K-2}}{(K-j)!(K+j)!}\le2e^{2K}
\]
by factorial log-convexity and \(K!\ge(K/e)^K\).
Hence \(A\le2Ke^{2K}(10.3N^2)^{K-1}<(78N^2)^K\), using
\(\cosh 1-1<1,\ R+1<10.3N^2,\ 2K\le10N^2\).

**Choice of rates.** Set \(z_j=(1+\cos((2j-1)\pi/(2K)))/2\).
These roots give A within a factor nine of its infimum over all node sets.
Indeed the monic node polynomial is \(2^{1-2K}T_K(2z-1)\), with
\(T_K(\cos u)=\cos(Ku)\), and its derivative at a root has modulus
at least \(K4^{1-K}\). Consequently
\[
 A\le[4(R+1)]^{K-1} < [(206/5)N^2]^{K-1}.
\]
Conversely for **any** nodes interpolate the polynomial
\(zT_{K-2}(2z-1)/2\). At the nodes its absolute value is at most
\(z_j/2\le\cosh t_j-1\). At \(-R\) its absolute value is at least
\(R(4R)^{K-2}/4\), since \(x+\sqrt{x^2-1}\ge4R\) for \(x=2R+1\).
This bounds A from below. The ratio is at most
\(8(1+1/R)^{K-1}\le 8/(1-5/(9N))<9\).
This comparison concerns worst-case amplification for polynomial
interpolation. The extremizing errors need not come from simplex laws.

## The tent and cubic

Since \(\Delta Dv=2\Delta P\) and \(\Delta D(v^3)=2\Delta P+4\Delta T\),
the needed even contributions are \(|\Delta D(|v|)|/2\) and
\(|\Delta D(|v|^3)|/4\), respectively. Write
\[
 |v|=1+s(1-s)(q(s)+v^2/2),\qquad q(s)=-4/(1+|v|)-v^2/2 .
\]
The periodic extension of q is continuous, with first derivative zero
at the endpoints and a jump of 16 in this derivative at the centre.
The smooth part of the second derivative is \(-32/(1+|v|)^3-4\)
with absolute integral 16 and total variation 56. Thus its parent q has
Fourier coefficients at frequencies \(2\pi n\) satisfying
\[
 |b_0|\le4.5,\qquad |b_n|\le
 \frac{16+\min(16,56/(2\pi |n|))}{(2\pi n)^2}\quad(n\ne0).
\]
Use integration by parts on the smooth part for the second alternative.
This gives \(.82/n^2\) globally off zero and \(.42/n^2\) for \(|n|>N\).
In particular \(\sum|b_n|<8\).

The low cosine response after multiplication by \(s(1-s)\) is
\((-1)^n(B-B'')(i\pi n)/2\). The polynomial correction costs at most
\((2!+4!)H/4\). After division by two the whole low contribution is
less than \(10H\). The [cubic calculation](r32_inkband.md) gives
\(8H\) after division by four. The exponential part in either is below
\(MN^{\sqrt2-7/2}/16\) since \(110N^{7/2}/3^N<1/16\) from N=16 on.

For the bands \(J<|n|\le2J,\ J=N,2N,\ldots\), the opposite-mark
Parseval estimate in that calculation bounds the absolute response by
\[
 M\left(\sum_{\rm band}|b_n|^2\right)^{1/2}
 \frac{.51e^{3/2}}{\sqrt2}e^{1/2}(2\pi J)^{\sqrt2}.
\]
For the tent the square root is at most \(.42\sqrt{2/3}J^{-3/2}\).
The geometric sum costs at most 18 since \(3/2-\sqrt2>1/12\)
and \((18/17)^{12}<2\). After division by two the coefficient is
at most \(450069975531/4040000000<112-1/16\). For the cube the previous
coefficient after division by four is below 1.87. This proves both bounds.

## A stronger asymptotic estimate by localization

For \(p=1,3\), let \(\rho=1/\log 2,\ \beta_*=\rho-\log_2\rho\).
Using the [local two-mark estimate (1)](r31_cuspscale.md) gives
\[
 |\Delta D(|v|^p)|\ll L+M N^{\beta_*-p}(1+\log N)^{-3/2}.
\]
The constants here are unspecified. This part is an analytic argument.

Extend the cusp as \(f(v)=\chi(v)|v|^p\) on the line, with a smooth
even compactly supported cutoff equal to one on \([-2,2]\).
Convolve f with \(N\psi(Nv)\) where the angular Fourier transform
of the real even Schwartz function \(\psi\) is smooth, supported in
\([-\pi,\pi]\), and identically one near zero. The Fourier transform of
f is integrable since its second derivative is a finite measure. The
convolution therefore costs \(O(H)\) by integrating cosines against its
Fourier transform on \([-\pi N,\pi N]\). Absolute interchange at bounded
frequencies follows from the positive hyperbolic product bound.

On \([-1,1]\) the residual is \(N^{-p}R_p(Nv)+O_A(N^{-A})\) with the
error bounded in \(C^3\) for every A, where
\(R_p(u)=|u|^p-(\psi*|\cdot|^p)(u)\). The cutoff error has this bound
by separation from the support of \(1-\chi\). Outside \([-1,1]\),
\(R_p\) and its derivatives decay faster than every power because
convolution reproduces each polynomial branch, leaving only the Schwartz
tail across zero.

In s coordinates split the central residual by a smooth symmetric dyadic
partition into a core of radius comparable to \(1/N\) and annuli with
doubling outer radii d up to \(1/4\), using differences of nested cutoffs.
Divide each piece by \(s(1-s)\) to get a profile h. On each such support
\(\|h\|_1\ll K_d d,\ \|h''\|_{\rm TV}\ll K_d/d\), with
\(K_d\ll_A N^{-p}(Nd)^{-A}\) by rescaling and the rapid decay.
The core allows a measure as second derivative. Estimate (1) now costs
\(O(M K_d d^{-\beta_*}(1+\log(1/d))^{-3/2})\) per piece.
Sum up to \(d=N^{-1/2}\) using comparable logarithms, then use the
rapid decay for larger d. The remaining smooth error, including the part
away from the centre, is symmetric and \(O_A(N^{-A})\) in \(C^3\).
Subtract its common endpoint value, killed by D. Division by \(s(1-s)\)
then gives a \(C^2\) quotient of the same order on the closed interval.
Its periodic Fourier coefficients are \(O_A(N^{-A}(1+|n|)^{-2})\)
by two integrations by parts allowing an endpoint derivative jump.
The same band estimate starting at J=1 (with an enlarged constant for
the finitely many small bands) and the bounded zero mode finish the proof.

## Replay

Run r32_inkband.py and then r32_noisyrates.py beside their JSON files.
The second script reads the first certificate. Its --red control lowers
78 to 77 and fails the sufficient comparison \(12463/160<77\).
This checks the scalar estimates only. It makes no optimality claim for
78 or for recovery from actual noisy simplex data.
