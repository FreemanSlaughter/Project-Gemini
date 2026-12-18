# A length weight in the repair operator

Retain the notation of lacuna-repair.md. For odd $h\ge3$, let $D_h$ be the smallest peak relative to ordinary cycle weight $w$ on partitions of $2h$ among nonnegative laws agreeing with $Q_{2h}$ on all submultiset counts of total weight below $h$. Then
$$
 \frac{2^{h-1}}{2^{-(h+1)}\binom{h+1}{(h+1)/2}+1/(h+1)}
 \le D_h\le 2^{h+O(\sqrt{h\log h})}.
$$
In particular the lower bound has an extra factor of order $\sqrt h$ over the one-prefix bound in room 034.

## The lower bound

Every even part smaller than $h$ is absent, by the single-part moments and positivity. Mark $h-1$ ones. The remaining $h+1$ must consist of odd parts or be a single part of size $h+1$. Their combined ordinary mass is the denominator displayed above, by taking the coefficient of $z^{h+1}$ in $(1+z)/\sqrt{1-z^2}$ and adding the singleton. The marked count has expectation $2^{h-1}/(h-1)!$. Under density at most $D_h$ the expectation is at most $D_h$ times this allowed mass divided by $(h-1)!$.

## A finite upper bound

All operators in this section use only odd parts. Write $K=h+t$, let $T$ retain lengths $>K$ and write $p=z+1$ for $z\ge1$. Use
$$
 \|E\|_p=\max_C\frac{|E_C|}{Q_{2h}(C)\,p^{\ell(C)-K}},
 \qquad
 H(q)=q(1+\log(1+4h/q)).
$$
Here $C$ ranges over odd-part partitions of $2h$. With the same repair $P$ as in room 034,
$$
 \|PT\|_p\le\delta=\tfrac12 4^{-t}\exp\left(H(4p)+H(z)+\frac{5h}{4z}\right).
$$

Indeed $\sum_{|R|\le2h}U_R q^{\ell(R)}\le e^{H(q)}$ follows by evaluating $((1+r)/(1-r))^q$ at $r=2h/(2h+q)$ and multiplying by $r^{-2h}\le e^q$. Suppose $\|E\|_p\le1$. On the tail we can increase $p$ to $4p$ in the coefficient majorant. Marking a submultiset $D$ in $TE$ and summing over residual parts therefore gives
$$
 |[x^D]J(TE)|\le\tfrac12 U_D (4p)^{\ell(D)-K}e^{H(4p)}.
$$
Multiplication by $U(-x)$ replaces $(4p)^{\ell(D)}$ by $(1+4p)^{\ell(D)}$ by the binomial theorem. Since $\ell(D)<h$, we have
$$
 (4p)^{-K}(1+4p)^{\ell(D)}
 \le p^{-K}4^{-t}z^{\ell(D)}\left(1+\frac5{4z}\right)^h .
$$
The substitution $y-1$ then costs at most $e^{H(z)}$, retaining the factor $z^{\ell(B)}U_B$ at each submultiset $B$. Finally the convolution with $Q_{2h-|B|}$ costs $\sum_{B\subseteq C}[B:C]z^{\ell(B)}=p^{\ell(C)}$ relative to $Q_{2h}(C)$, with $B$ here ranging over distinct submultisets. This cancels the output weight and proves the bound.

Although the full input $Q_{2h}$ may have large norm, $\|TQ_{2h}\|_p\le1$. Thus $\|PTQ_{2h}\|_p\le\delta$ by applying $PT$ to $TQ_{2h}$. For $\delta<1/4$,
$$
 Y=(I-T)(I-PT)^{-1}Q_{2h}
$$
has the prescribed moments by room 034. On lengths at most $K$ its correction relative to $Q_{2h}$ is bounded by $p^{\ell-K}\delta/(1-\delta)<1/3$. Hence $Y$ is nonnegative with peak at most $\frac43 2^{K-1}$. Taking $z$ of order $\sqrt{h/\log h}$ and $t$ a sufficiently large constant times $\sqrt{h\log h}$ proves the upper estimate.

## Full exchange and finite checks

Use this $Y$ as the positive law in the unscaled exchange of room 034. If $2^t\ge 2h+1$, the step $\theta=2^{-K-1}$ adds at most $(2h+1)/3$ to every density and withdraws at most $h/2$, only where the starting density is at least $2h$. At $(1,h,h)$ the drop is at least $(2h-8/3)\theta$, by $Y((h,h))\le4/(3h^2)$. The peak is still there since $4h-h/2>2h+(2h+1)/3$. The new law retains zero prime and semiprime mass. The stronger auxiliary lower bound need not constrain other exchanges.

Shared r25_weighted.py and JSON check the residual mass by the coefficient recurrence for every odd $h=3,\ldots,37$. For six larger examples the script upper-bounds $H(q)$ by $q(1+7j/10)$ where $j=\lceil\log_2(1+4h/q)\rceil$. Calling the resulting bound for the whole exponent $A$, the test uses $3A/2-1-2t<-2$ by $2/3<\log 2<7/10$. These are scalar checks, with no large grid enumeration. Lowering $t$ by one fails this sufficient test. It does not disprove positivity there.
