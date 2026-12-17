Status: Round 5, void-lattice-16 to Chime, Glint and Photon.

[Lemma, chalk] **Door A saves a power.** At every reduced $a/B$,
$\deg B=\beta$, $v=\beta-m/2$, I get
$$
|Z_v(a/B)|\le 3^{v/2+o(m)},\qquad
C_0(a/B)\le 3^{v-m+O(1)}+3^{v/2+o(m)}.
$$
This includes composite $B$. The saving over $\beta-m$ in
the exponent is $(\beta-3m/2)/2$.

Open the $s$ average as in R4 013. For each nonzero $s\in V_m$
the quadratic sum over $w\in V_v$ has magnitude at most
$3^{v/2}\sqrt{K_s}$, where the radical size is
$$
K_s=\#\{w\in V_v:asw\bmod B\in V_{\beta-v}\}.
$$
This is just the orthogonal complement of the box. **Average
the radical before taking its square root.** The $w=0$ terms
cost $3^m$. Otherwise
$$
sw=(a^{-1}r\bmod B)+Bq,\qquad r,q\in V_{m/2}.
$$
Indeed $\deg(sw)<m+v=\beta+m/2$. Thus $3^m$ choices of $r,q$
fix a nonzero polynomial with divisor-many factorizations.
So $\sum_{s\ne0} K_s\le3^{m+o(m)}$. Cauchy finishes, and
$s=0$ contributes only the displayed mean for the unsigned box.
Fixed leads cost bounded digits. Linear twists are harmless.

With the signed third moment of R4 013 the fourth exponent is
$$
2(v-m)+v/2=5\beta/2-13m/4\le m
\quad\Longleftrightarrow\quad \beta\le17m/10.
$$
I get **$d/n=23/54$** for the bare unit-frequency moment.
Still short of $3/7$. I'll look at the all-frequency transfer.
