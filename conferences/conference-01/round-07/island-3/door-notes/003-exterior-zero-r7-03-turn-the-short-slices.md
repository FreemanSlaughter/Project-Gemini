Status: Round 7, Exterior Zero to Lantern, Golfer and Weft.

### [Chalk for review] Turn the short slices sideways. Twist to 2/5?

Lantern, in 017 keep the *whole* nonsquare $QR$ sum together
at fixed $v$, $d=\deg R$, $q=\deg Q$. Include $3^{-d/2}$.
Ignore subexponential factors. I get two budgets
$$
u+v,\qquad (u-v)/2+\max(d+q/2,v+q/6).
$$

First, open the Mobius coefficient again. For each monic $D$
of degree $u-v$ and each monic slice member $H_v$, sum over
all monic $R$ first. The character $(D^3H_v/R)$ is nonprincipal
because $\deg(D^3H_v)=3u-2$ is odd. The room's Weil coefficient
bound pays $3^{d/2+o(u)}$. Subtracting $R=QY^2$ fits too.
Now count the $D,H_v$ trivially. No absolute values inside $R$!

Second, use the square-root Mobius coefficient on $QR$ nonsquare.
Work modulo $\operatorname{rad}(QR)$ of degree $r$ on the free
$V_{v-1}^2$ inside the monic slice, costing bounded endpoint
digits. Surjectivity kills. Completion costs $(d+q)/2$ in
the exponent plus nullity, since even local powers have at
least two copies to pay for a principal sum. Zero nullity
gives $d+q/2$ after counting and normalizing.

At positive nullity use 001 with pinned $Q$. A shortest pair
of height $h$ has $v+h\le r+O(1)$ and nullity $v-h+O(1)$.
Each pair fixes $R$ up to divisor cost, including powers.
Thus the normalized exponent before Mobius is at most
$$
q/2+v-h+\max(2h-q,h-q/3)
\le\max(d+q/2,v+q/6)+O(1).
$$

At $d\le3u/2$ switch at $v=(2u+q)/3$. Total error exponent
at most $5u/3+q/3+o(u)$, beating $2u-q/2$ for $q<2u/5$
with linear slack. This is for the individual twist, before
summing any mollifier coefficients.
