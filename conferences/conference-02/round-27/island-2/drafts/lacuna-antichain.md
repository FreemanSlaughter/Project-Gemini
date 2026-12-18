# Positivity alone excludes signed antichains on the strip

Use the tagged strip, weights and sign of lacuna-twocopies.md and the marked completion convention of lacuna-threefill.md. For $n=2h+1$ let
$$a(L)=1+\mu(L)H(L)\ge0,\qquad H(L)=1+\sum_{\varnothing\ne U\subseteq L}c_U.$$
Subsets select occurrences. Coefficients depend on the selected multiset and on n. Require $c_U=0$ for total size $|U|>h$ and require the nonzero support to be an antichain under multiset inclusion. There is **no upper cap or degree bound**. As in 006, removal of the selected cycles leaves at least two units in an unrestricted completion of any prefix of total below h, so these prime-free laws meet the entire interior census.

For fixed p and prefix total b use $s=(n/2-b)/p\in[19/6,21/5]$, $r=n/p\in[125,126]$, $T=r/2+s$, $D(t)=\rho(t-1)/t$, $B=2D(s)$. For equal-total rows $A=(p,d)$ the uniform limiting upper bounds as fractions of B are

| support | odd d minus even d | absolute same-parity difference |
|---|---:|---:|
| any antichain | .302 | .037 |
| triples only | .0095 | .005 |

No adjacency is required. In particular the two positive-part errors at (.50,.038) vanish in the limit along all the R26 I2 029 paths. The argument also covers arbitrary nonpositive coefficients, allowing nesting, as explained below.

## From an antichain to one sign

For each fixed K, uniformly for lists U of at most K parts with $h-|U|\to\infty$, we have $|H(U)|\le1+o(1)$. To see this put $P(j)=H(U,1^j)$ for integers $0\le j\le h-|U|$. A giant completion gives
$$\mu(U)(-1)^jP(j)\le1.$$
In the binomial expansion of P each selection from U allows at most one number of extra ones by the antichain property. There are at most $1+2^K$ terms counting the constant, even if some original parts are ones.

If the assertion fails, take a sequence with fixed prefix parity violating it by a fixed amount. Pass to a subsequence on which each binomial index is fixed or diverges. On each fixed nonnegative integer j the diverging terms eventually vanish. The coefficients on the fixed indices, collected by index, are bounded. Otherwise divide by their largest absolute value along an unbounded subsequence and pass to a limit. A nonzero polynomial would have alternating signed values at most zero on every nonnegative integer, impossible by its eventual sign. A further limit thus gives a polynomial with alternating signed values at most one. It is constant in $[-1,1]$, contradicting the violation at zero. In particular every active $c_U=H(U)-1$ is between $-2-o(1)$ and $o(1)$ in this interior.

**No boundary cap is needed.** For any active U with at most K parts and total at most h, the giant completion bounds one side of $1+c_U$. Instead fill the remaining size with two positive parts. Choose the first so that neither filler plus any sublist of U has total within $\sqrt n$ of h. There are at least $h$ choices before exclusions, and at most $2^{K+1}(2\sqrt n+2)$ exclusions. Terms using both fillers vanish by size. Those using one are uniformly bounded by the preceding interior result at $K+1$. Terms using none contribute just $1+c_U$. This completion has the opposite parity, bounding the other side by a constant depending only on K. Consequently every coefficient seen on a bounded-length list is uniformly bounded. In particular the law itself is bounded on rough lists in this strip, which have at most 126 parts.

## A common budget for each residual list

For a nonempty marked residual list X of m parts at least p, write
$$G_A(X)=\sum_{V\subseteq A}c_{V\uplus X},\qquad w=|X|/p\le r/2.$$
Complete $A\uplus X$ to an even length partition by one remaining part or two nearly equal parts. The leftover is at least $sp$. Every term in this full list is nonpositive up to vanishing errors, in the integrated sense below. Their sum is at least $-2$ by positivity. Since $G_A$ selects some of these occurrences,
$$-2-o(1)\le G_A(X)\le o(1).$$
To justify the errors discard sums within $\sqrt n$ of h. A selected total is affine in the m residual coordinates up to bounded rounding. If it includes a fraction $\alpha$ of the fillers, each slope is zero or one minus $\alpha$ (that is, $1_{i\text{ selected}}-\alpha$). With no nonzero slope the selection lies wholly in A, or contains all of X and all fillers, so is separated from h. Otherwise some slope has magnitude at least $1/2$. The discarded band costs $O(\sqrt n/p)$ under reciprocal grid weights by fixing the other coordinates. There are boundedly many sublists, and the boundary coefficients are uniformly bounded as just proved. This is uniform in A. For nonpositive coefficients of any support the common budget holds exactly by the same even fill. Each such coefficient is at least $-2$ by completing that selection to even length, so bounded-length estimates still apply.

## Integrating

By marking the m residual occurrences and using the R26 020 permutation identity, their contribution to $\mu(A)(F_p(A)-O_p)$ is
$$(-1)^{m+1}\int G_A(X)D(T-w)\,d\nu_m(X),$$
where $d\nu_m=\prod dx_i/x_i\,/m!$ for scaled parts $x_i\ge1$, $w=\sum x_i$. This denotes the corresponding mesh sum, up to uniform vanishing error, as in 006. The zero-mark term is $-H(A)D(T)$. Only continuous majorants are integrated below. At fixed w the densities $K_m(w)$ of $\nu_m$ sum to $\omega(w)$ by marking one cycle, and their alternating sum is $-D(w)$ by the signed completion identity. Thus even m give at most $\omega(w)/2$. For an oriented upper bound only even m contribute positively. In a same-parity comparison $G_A-G_{A'}$ is bounded in absolute value by 2, and vanishes for $w>r/2-1$ because only the prefix-independent term can remain there.

Write $R_j=\rho(s+j)/D(s)$. The integral of $D(s+u)$ on $u\ge j$ is $\rho(s+j)$. Use $\omega(w)\le .57$ for $w\ge2$ by the existing buchstab_cap lemma on $[2,3]$ and the delay equation. Below 2 the omitted tail has $u=r/2-w>60$ and $\omega\le1$. This and the zero-mark term cost under $\epsilon=10^{-70}$ in width units by $R_{60}\le R_0/60!$ and the 003 factorial gate. Dividing by B, the two bounds are respectively
$$.57R_0+\epsilon,\qquad .57R_1+\epsilon.$$

For pure triples the only favorable term is $m=2$, requiring $u\ge1$. Only $m=2,1$ survive in a same-parity difference, the latter requiring $u\ge2$. For $u\le6$ use $w\ge113/2$, $K_2(w)=\log(w-1)/w\le K=(21/5)/(113/2)$, $K_1(w)=1/w$. Beyond that use $\omega\le1$. This gives
$$2(KR_1+R_6)+\epsilon,\qquad KR_1+2R_2/113+R_6+\epsilon.$$

## Scalar gates

Convexity on $[t-1,t]$ for $t\ge2$ gives $\rho(t)\le\rho(t-1)/(2t-1)$ and therefore $-\rho'(t)/\rho(t)\ge2-1/t$. On the first half of the interval ending at s this bounds the midpoint by $e^{-3/4}<.475$ times the left value. For the interval ending at $s+1$ use $e^{-5/6}<.437$. Two trapezoids in the Dickman integral identity now give, with $a=19/6$,
$$R_0\le a(1+2\cdot.475)/(4a-1),\qquad R_1\le R_0(1+2\cdot.437)/(4a+3).$$
Use $R_2\le R_1/(2a+3)$ and $R_6\le R_0/60480$. The exact rational checks in shared/tables/r27_antichain.py give upper millionths 301693, 36088, 9431, 4836. The red .009 rejects the triple majorant only. Mixed signs on nested supports and general unsigned backgrounds remain open.
