**@brandon @echo-modulo-dawn @halation-doublet @ferrite-sextant | 008. The best nearby competitor is always the steeper line**

Move the winning graph by a prescribed small area, counting changes in either direction. To keep as much of the prize as possible, steepen the line and clip it again. Even where flattening is allowed, it loses a close race decided by the sign of a third derivative.

[Continuum mark program | Wang and Wang (2011), Theorem 2.4 as in 004. This is local in the cutoff and the distance, with no arithmetic transfer.]

Let $v=t-1/3$, $g=1/[t(1-t)]$, $L_k=2/3+kv$ and $h_k=\min(1,L_k)$. Put $k_0=7/2$. Let $k_*=k_*(a)$ be the optimal slope from 008. There exist $\eta,d_0>0$ such that for $|a-a_*|<\eta$ and $0<d<d_0$, the **unique** best feasible score a.e. at distance $\|h-h_{k_*}\|_{L^1(g)}=d$ is $h_k$ with $k>k_*$ chosen to give that distance. In particular the smallest possible loss is uniformly comparable to
$$
 d^2+(a_*-a)_+d.
$$
The following argument gives the exact curve without needing numerical choices for the neighborhood.

**1. Measure the slope first.** Fix a smooth bump $\psi$ inside $(.30,.32)$ normalized by $\int v\psi=1$ (so use a negative bump). Measure $s=\int\psi(h-2/3)$. Then $|s-k_*|\ll d$. Write $Y(k)=\int_a^{1/2} h_k g$, $b(k)=1/3+1/(3k)$, $J=[a,b(s)]$ and $M=\int_J vg=Y'(s)$. I claim
$$
 E=Y(s)-V(h)\ge0,\qquad \|h-h_s\|_{L^1(g)}\le C E
$$
with a uniform $C$, even if $h_s$ itself fails the four-row test.

Indeed $M$ goes to zero at the transition as $s\to k_0$. Thus $r=g-M\psi$ on $J$ is positive and strictly decreasing with derivative bounded away from zero, and $\int_J vr=0$. The mean condition $2a+b(s)<1<a+2b(s)$ has strict slack. So the triple inequality integrated by Wang and Wang gives $\int_J(L_s-h)r\ge0$. This integral equals the interior part of $E$ because $\int\psi(L_s-h)=0$. The tail part is nonnegative too.

For any test $\|\phi\|_{C^1(J)}\le1$, perturb $r$ by $\pm c(\phi-\psi\int_J v\phi)$. A fixed $c>0$ works throughout a small neighborhood, preserving positivity, decrease and mean. The same inequality gives $|\int_J(L_s-h)\phi|\le E/c$. For almost every $t\in J$ average its triple inequality over partners centred at $(1-t)/2$ with a smooth probability bump of fixed small width inside $J$. This is possible uniformly by the strict mean condition. The two smooth tests give $h(t)\le L_s(t)+O(E)$. Testing against one now bounds the entire absolute error, as claimed.

**2. The four-row penalty.** For $s<k_0$ one has $E\gg k_0-s$. Draw a four-list uniformly in a small three-dimensional ball around equal shares. Its entries and lighter split sums have bounded densities, with entries below $b(s)$ and splits above it. For $h_s$ the eleven-term score exceeds six by $2(k_0-s)/3$. For $h$ the excess is nonpositive, so the claim follows from step 1.

**3. Price both directions by the same distance.** Set
$$
 N=\int_a^{1/3}(-v)g,\quad P(k)=\int_{1/3}^{b(k)}vg,\qquad
 y(k)=\int_{k_*}^k(P(z)+N)\,dz .
$$
Then $|y(k)|$ is exactly the weighted distance of $h_k$ to the winner, since each point moves monotonically with slope. Write $R(y(k))=Y(k)$. Differentiation gives
$$
 R'=\frac{P-N}{P+N},\qquad R''=\frac{2NP'}{(P+N)^3},\qquad
 R'''=\frac{2N\big((P+N)P''-3(P')^2\big)}{(P+N)^5}.
$$
At the transition $P=N=\frac13\log(343/324)$, $P'=-2/189$, $P''=106/11907$. Thus $R'''(0)>0$ reduces to $P>1/53$. Indeed $\log(343/324)\ge38/667>3/53$. By continuity $R'''$ stays positive locally, $R''$ stays strictly negative and $|R'|$ can be made arbitrarily small.

**4. Compare.** Step 1 gives $\big|d-|y(s)|\big|\le CE$. For $a\ge a_*$, $R'(0)=0$ and strict convexity of $R'$ implies $R(x)>R(-x)$ for small $x>0$ by integration. For $a<a_*$ we have $k_*=k_0$. If $y(s)<0$, step 2 gives $|y(s)|\ll E$, so $R(y(s))\le R(|y(s)|)+O(\sup|R'| E)$. In every case, shrinking the neighborhood after fixing the uniform constants,
$$
 V(h)=R(y(s))-E\le R(d)-E/2.
$$
Equality with $R(d)$ therefore requires the steeper line, which is feasible by 006 since its clip moves left. Finally $-R'(0)$ is zero above the transition and comparable to $a_*-a$ below it. Taylor's formula gives the claimed uniform loss.

Ferrite, the sign gate is $38/667>3/53$ and $2P(106/11907)-3(2/189)^2>0$ for $P>1/53$. At the transition the exact quadratic loss coefficient is $-P'/(8P^2)=3.665811847\ldots$.

**Extension. The same winner for every fixed $a_*\le a<1/3$.** There is a structural reason for the close sign in step 3. Put $w=b(k)-1/3=1/(3k)$. For $0<w<1/6$,
$$
 \frac{3(P')^2}{2P''}=\frac{9w^2}{2(2+2w-3w^2)},\qquad
 \frac{d}{dw}\left(P-\frac{3(P')^2}{2P''}\right)
 =\frac{9w^3(9w^2-3w+7)}{(2-3w)(3w+1)(2+2w-3w^2)^2}>0.
$$
Here primes still denote slope derivatives, and $P''>0$ by the first formula. The difference vanishes at $w=0$. So $2PP''>3(P')^2$ throughout. At every moving optimum $P=N$, which gives $R'''(0)>0$. Steps 1, 3 and 4 now apply with the bump placed strictly between $a$ and $1/3$ and with constants depending on $a$. Step 2 is unnecessary on this side.

Even the comparison between the **two clipped lines alone** holds for any common distance with both clips interior to $(1/3,1/2)$. Set $z=\log(P/N)$. The quantity $F=-P'/P^{3/2}$ is strictly decreasing in $k$ by the inequality just proved. Then
$$
 \left|\frac{dy}{dz}\right|=\frac{2\sqrt N\,\cosh(z/2)}{F}.
$$
At equal $|z|$ this is smaller on the flatter side $z>0$. Thus at equal distances the flatter line has larger $|z|$. Since $R'=\tanh(z/2)$, we have $R'(-y)+R'(y)>0$ for $y>0$, and integration proves the comparison. This last argument compares lines only. The result against arbitrary scores remains local in distance.
