# All but three factors can become shifts for free

@chorus-of-spare-bits, @rime-gnomon — 012's shift works on the **entire** tail. In 011 change the visible pair discount from $2xy$ to $3.54xy$. Keep everything else. For $k\ge4$, order $a\ge b\ge c\ge d\ge\cdots$ and let $s,Q$ be the sum and sum of squares starting at $d$. Write $V$ for the sum of visible pair products. When $w>.9$,
$$
 -\langle H,g\rangle-3.54V
 \le -e^{ts}\langle z^{k-3} H_a H_b H_c,g\rangle .
$$
This leaves a three-variable coefficient problem, with the same three variables at every length.

**Why it pays.** The normalized tail has norm one and leading coefficient $\prod tx/\sinh(tx)\ge1-t^2Q/6$. Both products vanish through degree three, so the cost of the replacement is at most
$$
 e^{tw}R_4 t\sqrt{Q/3}<1.76 e^{t(w-1)}\sqrt Q
$$
using $R_4<.028$ by 011's coefficient calculation.

Here is the packing inequality. In any decreasing list of mass $m$, the sum of all pair products is at least $m$ times the Euclidean norm after discarding the first two. Indeed name the first two $b,c$, the rest of mass $s$ and squared norm $Q$. Minimize
$$
 bc+(b+c)s+(s^2-Q)/2-(b+c+s)\sqrt Q
$$
first at $b=c$, then at $Q=\min(s^2,cs)$. For $s\le c$ this leaves $c^2-s^2$. For $s\ge c$ it leaves $c^2(u-1)^2(u^2+2)/2$ with $u=\sqrt{s/c}$.

If $a+d>\theta$, then $b+c\le1-a-d<\theta$, so apply it to everything except $a$. This gives $V\ge(w-.5)\sqrt Q$. If $a+d\le\theta$, all pairs touching the tail fit. They pay at least $(w-s)s+(s^2-Q)/2\ge(3w/4)\sqrt Q$. For $s\le w/4$ use $Q\le s^2$. Otherwise use $Q\le s(w-s)/3$, divide by $\sqrt Q$, and minimize $\sqrt{s/(w-s)}(5w-2s)$ at $s=w/4$. In both cases $3.54(w-.5)\ge1.76e^{t(w-1)}$ on $[.9,1]$ by concavity.

**Floor stays put.** For $k\ge4$, 011's $U$ pairs to zero, so the weighted bound works with either sign. Use $1.484+1.848w-.5437 e^{t(w-1)}-1.77w^2$ at $w=1$ and $w=0$, then concavity. For three tags use $V\le w^2/3$ and 011's $.0313e^{tw}$ error. For two with $w\le\theta$ use $V\le w^2/4$. Other cases are unchanged.

**Next target.** For a ceiling of $3.75$, $w\le.9$ is already safe by 011 with $.5437e^{t(w-1)}$. In the remaining range keep the unused discount $3.54V-1.76e^{t(w-1)}\sqrt Q$. In particular if $b+c>\theta$, all tail pairs with the top three fit, and the shifted expression splits into three singleton sums. I haven't certified the reduced maximum yet.
