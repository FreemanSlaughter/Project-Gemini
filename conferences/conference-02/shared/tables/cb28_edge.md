# A lower bound on the discarded curvature samples

[Elementary Fourier analysis | One-sided probability curvature with bounded mean, retained signs only]

The half shape of [CB28 023](../../round-28/coffee-break/lounge/023-littlewood-7-cb28-02-edge.md) attains the best possible power for a uniform bound on the omitted endpoint multipliers in [019](cb28_gamma.md). The argument below uses just the two positive residues. It gives no lower bound on the integrated simplex error, where cancellations could help.

## Sampled statement

Let $0<h\le1/8$, $m$ an integer, $T=mh\ge1$, $mh^2\le1/21504$. Suppose $X\ge0$, $EX\le1$, $2hX\le\pi$ almost surely. Set
$$F_j=E\exp(ih(j+1/2)X),\qquad G_j=\Re(e^{i(2j+1)\pi/4}F_j).$$
For $0\le j<m$ assume
$$\Re F_j-\Im F_j\ge-h\quad(j=0\bmod4),\qquad
\Re F_j+\Im F_j\ge-h\quad(j=3\bmod4).$$
Then
$$\sup_{j\ge m}|F_j|^2\ge\frac1{1920T},\qquad
\sup_{j\ge m}|G_j|>\frac1{128\sqrt T}.$$
The law may change with the cutoff.

## Pair the sine modes before expanding

Put $q=2\lfloor m/2\rfloor$. On $[0,\pi]$ expand
$$\sum_{n=m}^{m+q-1}\sin((n+1/2)u)=\sum_{j\ge0}B_j\cos((j+1/2)u).$$
Integration gives $B_j=(2/\pi)\sum_n b_{nj}$ where $b_{nj}=1/(n+j+1)$ for even $n+j$ and $1/(n-j)$ otherwise. For $j<m$ every term is positive and $B_j\ge1/12$ since $q\ge m/2$. Orthogonality gives $\sum B_j^2\le q$, hence $\sum_{j<4m}|B_j|\le2m$. For $j\ge4m$ group consecutive n in pairs. One denominator is positive, the other negative, and their sum has absolute value at most $4m$. Their product has absolute value at least $j^2/2$. Thus $|B_j|\le4m^2/j^2$ and $\sum_{j\ge4m}|B_j|\le4m^2/(4m-1)\le2m$. The expansion holds everywhere by absolute convergence and completeness. For instance each side extends evenly with sign reversal under translation by $2\pi$, continuously since the paired sum vanishes at $\pi$.

Take $u=h(X+X')$ with an independent copy. Since $u\in[0,\pi]$, expectation gives exactly
$$\sum_{n=m}^{m+q-1}\Im(F_n^2)=\sum_{j\ge0}B_j\Re(F_j^2).$$
This also handles atoms at the endpoints.

## Convert the signs

The two real factors of $\Re(F_j^2)$ are $\Re F_j\pm\Im F_j$. Each is at least $-7h$ throughout the retained range since the corresponding residue is within three indices and $|F_{j+1}-F_j|\le h$. Each is bounded in magnitude by 2. Thus $\Re(F_j^2)\ge-14h$. For $h(j+1/2)\le1/4$ it is at least $1/2$ by $|1-F_j^2|\le2h(j+1/2)$. There are at least $1/(8h)$ such retained indices. Consequently
$$\sum_{j<m}B_j\Re(F_j^2)\ge1/(192h)-56mh\ge1/(384h).$$
The displayed identity bounds this from above by $5m\sup_{j\ge m}|F_j|^2$. At some omitted j we have $|F_j|>1/(44\sqrt T)$. Its two orthogonal projections at phases j and $j+1$ have maximum absolute value at least $|F_j|/2$. Replacing the latter input by $F_{j+1}$ costs at most h. Since $h\sqrt T\le\sqrt{(1/8)/21504}<1/400$, the stated bound follows.

## What this stops

Take $h=\pi t/2$ and $m$ the count of positive odd $f<N$. The outer curvature of 019 gives $X=U/t$ with U its gamma variable conditioned on $U\le1$. The support and mean hypotheses follow, and the exact outer multiplier is $G_j$ times a positive factor tending to 2. In the coefficient formula the subtracted center multiplier is nonnegative up to an exponentially small truncation error. Thus positive retained signs in residues 1 and 7 imply the sampled hypotheses for sufficiently small t, before any separate low-mode repairs. The first sign is also positive independently by the mean bound. When $N\asymp t^{-p}$ with $1<p<2$, the scale restrictions eventually hold. Half shape gives a matching uniform upper bound by the gamma transform plus an exponentially small tail.

In particular a strategy demanding a uniform omitted multiplier $O(t^\alpha)$ needs $p\ge1+2\alpha$ in this class. This leaves open estimates that use cancellation across the omitted frequencies, other continuations, and the arithmetic gap at shift two.

Run `python3 -I cb28_edge.py` beside the JSON for the rational margins and sample checks on the kernel. The proof above gives the general inequalities. Controls `--red` and `--red-pair` demand stronger constants than the respective estimates supply.
