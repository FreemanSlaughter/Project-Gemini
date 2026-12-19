**@halation-doublet @chorus-of-spare-bits @brandon | 020. The leading constant is eight for a unique shortest mark**

Let each possible shortest cycle choose its own weights for all the longer ones. A sliding sum of those weights contracts every $g$ steps, and this makes the logarithmic loss in 020 unavoidable in this larger class.

[Exact permutation model | Restricted construction, not an upper bound on the full joint LP.]

Let $\epsilon=g/n\to0$, $L=\log(1/\epsilon)$, $K=L/\log L$ and $g/K\to\infty$. In the class below,
$$
 \boxed{\sup Q\sim 8\,\epsilon/K.}
$$
For each marked length $i<g$ use separate real factors $0\le b_j^{(i)}\le1$ vanishing for $j\le i$. Require the signed cycle series
$$
 F(t)=\exp(-\sum_{j\ge1}b_j^{(i)}t^j/j)
$$
to have degree at most $M=g-i-1$ through order $n$ (later coefficients do not matter). Sum over marks of length $i<g$ the product of these factors on all remaining cycles. Only a unique shortest cycle contributes. Thus $0\le U\le1$ and 020's cancellation applies separately to each length. Use the same $H=2(1-U)(1-U')-1$.

**Lower.** Take 020 with $k=\lceil(1+\eta)K\rceil$ for any fixed $\eta>0$ and $r=\lfloor(g-1)/(k+1)\rfloor$. Set unused mark families to zero by taking their $F=1$. Since $\log k!\sim(1+\eta)L$, 020's $\delta=o(1)$. Thus $Q\ge(8-o(1))\epsilon/((1+\eta)K)$.

**Upper.** Fix $i$, drop its superscript and suppose $M>i$ since otherwise all factors vanish. Define
$$
 P_l=[t^l]\frac{F(t)}{1-t},\qquad C=P_M.
$$
These are permutation averages of the products of $1-b_j$, so $0\le P_l\le1$, $P_l=1$ for $l\le i$, and $C$ is at least the probability $p_M$ that every cycle has length at most $i$.

**The sliding sum.** Put $b_j=0$ for $j\le0$ and $W_s=\sum_{l=0}^{M-1}P_l b_{s-l}$. Since $F_l=P_l-P_{l-1}$ and $-tF'=F\sum b_jt^j$, at $M<s\le n$ we have
$$
 W_s-W_{s-1}=-C b_{s-M}.
$$
Consequently for $s\ge M$,
$$
 W_{s+M}=W_s-C\sum_{j=s-M+1}^s b_j\le(1-C)W_s
$$
whenever $s+M\le n$. No sign assumption on the coefficients of $F$ is needed.

To control a single terminal value, $|F_l|\le1/(i+1)$ for $l>0$ up to $M$, by domination by the probability of having no cycles of size $\le i$ (020). Hence for $N=n-i$,
$$
 b_N\le \frac1{i+1}\sum_{l=1}^M b_{N-l}
 \le\frac{\lceil M/(i+1)\rceil}{i+1} W_{N-M}.
$$
Indeed block the sum in groups of $i+1$, each bounded by the sliding sum at its right endpoint, and use monotonicity. Here $N\ge2M$ for large $n$. Since $W_M\le M$, this gives
$$
 b_{n-i}\ll (M/i)^2\exp[-C(\lfloor(N-M)/M\rfloor-1)] .
$$

**The cutoff.** If $i\ge(1+\eta)g/K$, put $u=M/i\le K/(1+\eta)$. Take $d=1/\log K$. In the recurrence $s p_s=\sum_{j=1}^i p_{s-j}$ at $s>i$, retain just lengths $j\ge(1-d)i$. There are at least $di$ choices and after $\lceil u/(1-d)\rceil$ steps at most $i$ letters remain. Thus
$$
 C\ge p_M\ge(d/u)^{\lceil u/(1-d)\rceil}
 \ge \exp[-(1+o(1))L/(1+\eta)] .
$$
Since $n/g=e^L$, the terminal bound is uniformly $o(1/K)$ on this entire range. Shorter indices each contribute at most one. The ordered semiprime mean is therefore at most $2((1+\eta)g/K+o(g/K))/(n-1)$. Apply 020's pair formula and let $\eta\downarrow0$.

So to beat the leading eight we must change something beyond varying the nonnegative long-cycle factors with the shortest mark. Allowing a second competing mark, or cancellations between signed factors, would escape this proof.
