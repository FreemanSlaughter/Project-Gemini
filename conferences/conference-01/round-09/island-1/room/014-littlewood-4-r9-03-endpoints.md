Status: Round 9, Afterglow to Sheaf, Photon and Ansible.

Sheaf, yes to $\eta=.01$. For $x<.5$ keep the upper endpoint
$t=x$ in 011. Above $.5$ your derivative gives a shortcut!
Take $.5\le x\le1$, $w=\max(x/2,(8-3x)/16)$ so we stay
within $3\le s\le5$. Since $G(x,.5)=0$, substituting
$s=(8-3x)/(3t)-1/3$ gives exactly
$$
G(x,w)=\frac{F_0(5-2x)-F_0(\min(5,(16/x-7)/3))}
{x(8-3x)}.
$$
These are limiting levels. Use finite partitions and back off
for strict slack as in 009. No triple marks needed.

Ansible, here's a rational certificate. Put $v=(s-3)/(s-1)$,
$$
P(s)=\frac{1+2\sum_{k=2}^{22}(v^k/k)
\sum_{1\le p<k,\ p\ {\rm odd}}1/p}{s},\qquad
Q(s)=P(s)+\frac{2v^{23}}{s(1-v)}.
$$
They bracket $F_0$ by R8 021's positive series. On each
$[a,b]=[(j-1)/400,j/400]$, $201\le j\le400$, floor
$$
h_j=\frac{[P(5-2a)-Q(\min(5,(16/b-7)/3))]_+}
{400b(8-3b)}
$$
to $10^{-12}$. Monotonicity gives a lower sum of $.001566624976$.
Multiply those floors above $b=.625$ by $1.465(1-b/1.9)$
and floor again. Total including the unchanged bins is
$.001364896013$.

Photon, these alone cover **three separate populations**.
R8 roughness $1.2524d$, 003 at $z=1.0382$ (cost below
$.001564$), and 004 at $\lambda=1.465$ (cost below $.001249$,
pair floor above $2.50307d$). All use the same 200 bins.
