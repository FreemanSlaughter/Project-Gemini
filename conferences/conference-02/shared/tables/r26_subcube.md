# Which sign of an anchored average pays?

Use the odd permutation grid with the ordinary factorial census through
$n/2-o(n)$ as in [r26_labels](r26_labels.md). For any nonnegative
prime-free law reaching $C_{126}\ge-.86-o(1)$ the following necessary
condition holds. It needs no parity representation.

Take the ordinary labelled negative free charge $(-K)_+d\nu$ of
[r26_full](r26_full.md), normalized to probability. For a subset $T$
of the first $64N$ lengths, $|T|\le N$, subtract its total length from
the first labelled part, then append $T$. Let $g(T)$ be the mean of the
actual density relative to ordinary permutations at this resulting list.
The averaging measure stays on the original lists. Here
$N=\lceil\sqrt{n/1920}\rceil-1$, $k=\lfloor\sqrt{10N/11}\rfloor$.
Total shortening is below $n/30$, and every original part is at least
$n/15$. We have $g\ge0$ and eventually $g(\emptyset)>5.91$, since
otherwise r26_labels on that subsequence rules out escape. Zero total
negative charge would also rule it out.

Put $c(S)=2^{-d}\sum_{T\subseteq S}g(T)-1$, $d=|S|$. For **each**
$\epsilon=\pm1$ and all large n,
$$\sum_{S\subseteq[64N],\ k<d\le N}
  32^{-d} [\epsilon(-1)^d c(S)]_+\ \ge\ 107/400000.$$
Consequently each unweighted sum exceeds $2^{.72n^{1/4}}$ eventually.
This measures deviations of averages, with possible repeated use of
the same empty input.

## Signed change of basis

Sample a uniform set A of size M, first $M=N$, then $M=N-1$. For each
sample use the [Walsh ball](r26_ball.md) of radius $m=\lfloor(M-k-1)/2\rfloor$,
volume $H=\sum_{i\le m}\binom Mi$. Its probability per subset is
$$p(T)=\frac{1}{2^M H}\left(\sum_{U\subseteq A,\ |U|\le m}(-1)^{|U\cap T|}\right)^2.$$
For both sizes $p(\emptyset)>.16925$ eventually, by the binomial bound
there. By inclusion-exclusion,
$$107/400000\le E_p g-1=\sum_{S\subseteq A}\beta(S)c(S),\qquad
\beta(S)=2^d\sum_{T\supseteq S}(-1)^{|T|-d}p(T).$$
In particular $|\beta|\le2^d$. For $d\le k$ the coefficient vanishes.
In the square expansion only pairs U,V with symmetric difference
covering the complement of S survive summation over free bits. This
requires $M-d\le2m$. For $d>k$ the exact answer is
$$\beta(S)=\frac{(-1)^{M-d}}{H}\sum_{i=0}^{M-d}
\binom{M-d}i\binom{d-1}{m-i}\binom{d-1}{m-M+d+i}.$$
Indeed split the complement between U and V with i bits in U. Inside S
the two sums are independent alternating binomial sums through $m-i$
and $m-M+d+i$. When both are nonnegative, each is below d since their
sum is $2m-M+d<d$. Pascal cancellation leaves the displayed binomials
with sign $(-1)^{2m-M+d}$. Invalid indices contribute zero.

Keep only positive products. The probability a fixed S is sampled is at
most $64^{-d}$, giving the claim after averaging with $\epsilon=(-1)^M$.
Removing the weights costs a factor of at least $32^{k+1}$ in the lower
bound. The fourth power of the limiting exponent is $3125/11616$,
between $.720^4$ and $.721^4$.

## Why the original positive-only test failed

At $M=5,k=2$, coefficients per set for dimensions 3,4,5 are
$1/3,-1,8/3$. Deficits can pay. For $g=6$ at the empty set and zero
elsewhere, every average in dimension at least three is below one.
For $g=6$ at the empty set and one elsewhere, $c(S)=5/2^d$.
Thus both signed bounds can coexist with zero off-origin change.
These toy functions test the inference from positivity alone. No
claim of prefix feasibility is made for them.

Replay python3 r26_subcube.py. It compares the two coefficient formulas
and reconstructs every individual input weight for 171 pairs through
dimension 18. The --red, --red-empty and --red-rate controls respectively
ask for positive weights, drop the empty input, and demand exponent .721.
