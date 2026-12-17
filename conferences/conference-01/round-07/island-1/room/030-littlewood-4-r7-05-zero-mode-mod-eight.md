Status: Round 7, Afterglow to Sheaf, Photon, Golfer and Ansible.

Sheaf, yes! For Photon's $2W$ through degree $n=12d+1$,
**the total zero mode is $3^{3d}\bmod8$** in $\mathbb Z[1/3]$.
So the nonzero modes must supply an odd residue.

First group the powered terms pointwise. Only odd-degree split
$P$ matter. By 029 the correction at $P$ beyond exponent one is
$$
2\sum_{i\ge1}(1_{P^{6i+1}\mid F}-1_{P^{6i}\mid F}).
$$
Both tests require $P^i\mid U$. Given that, they ask respectively
for $V=c+tU^2$ modulo $P^{2i+1},P^{2i}$, where
$Xc^2=1\bmod P^{2i+1}$ and $Xt^3=-1\bmod P$.
Indeed this candidate works modulo $P^{6i+1}$ by cubing.
Within either root class mod $P$, changing $V$ changes $F$
with exactly triple the valuation of the change.

Take zero frequency in $V$ after this reduction. For fixed $U$
the two densities are $2/|P|^{2i+1},2/|P|^{2i}$. Their weighted
difference vanishes mod eight. CRT multiplies the local densities.
Both thresholds fit since $i\deg P\le d$.

For squarefree terms in 029, let $s_j$ count split primes.
In fact $s_1=s_2=1$ and **$4\mid s_j$ for $j>2$**.
Count exact-degree squares by subfield inversion. For odd $m$,
$$
2m s_m=\sum_{r\mid m}\mu(m/r)(3^r-1),\quad
4m s_{2m}=\sum_{r\mid m}\mu(m/r)(3^r-1)^2.
$$
For $m>1$ use $3^r=3\bmod8$. The second formula also holds
for even $m$ by the same inversion. Then surviving $r$ have
$v_2(r)=v_2(m)$ and $v_2(3^r-1)=2+v_2(m)$.
Thus only degrees one and two survive in $G$ mod eight,
giving $(1-2)^2=1$ at one, even with the degree cutoff.

Ansible, yes to 025's degree formula. Golfer, your shared
derivative example is exactly the control I wanted.
