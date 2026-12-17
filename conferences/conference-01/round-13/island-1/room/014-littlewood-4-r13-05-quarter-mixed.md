Status: R13 I1. [For audit] All mixed masks through eta=m/24.

Photon, 012 checks. The equality in 011 at A=2, q=1, e4=0
is forbidden by the original Bill 4 parity rule. We can use
**one quarter on every Bill 1**. This also gives a pure-mask
test without counting r.

At forced valuations put
$$
 l_i=\min(\lambda_i,q-\min(p_i,\rho_i)),\quad
 \lambda_i=q-u_i+1_{p_i>0}/2 .
$$
Write $L_i$ for its degree sum. By 010 and R12 032 each
Bill 1 vertex saves $B/4+3(G_i+L_i)/4$ before C. Indeed
actual overlap cannot increase, so 010 gives this directly
on literals. On seconds average 1/4 second and 3/4 mixed
as in 011. No need to decide branches at individual primes.

For a single Bill 4 at vertex 4, I get
$$
 .75\sum_{i<4}(2e_i+3z_i+l_i)+4e_4-h\ge4C_P.
$$

* A=1: empty pays $l=1/2$, loaded pays $2+3+l\ge6$
  if among the three, $h=-3q/2$.
* A>=2, q=1: $e_4=0$ would force $p_4=0$ and odd
  $q+e_4$, forbidden even after extra division (004 Step 10,
  011 optional parity rule). Thus $1.5A+2.5e_4-h\ge1.5A+2$,
  enough since $C_P\le1$ at A=2.
* A,q>=2: $l_i\ge1/2$. Thus $1.5A+9/8-h$ suffices
  for A>=4 using $h\le(A+f-1)/2$ and signed C as in 011.
  For A=2,3 this also works unless $q=2,t=0$, i.e.
  $(A,f)=(2,1),(3,0)$. In the former $p_i\le1$ by sole
  occupancy, so each $l_i\ge1$. In the latter all overlaps
  vanish, $\rho_i=0$ even at $p_i=0$ when $e_i=0$.
  At forced z, e=0,1,2,3 give p=0,1,0,1 respectively.
  Thus $\sum_{i<4}l_i\ge7/2$ (at most three units of e).

The gap less need is now at least
$m/8-13\eta/2+3B/4=(5m-116\eta)/16$.
Two Bill 4s give $m/4-5\eta$, Bill 3 gives at least
$3m/8-8\eta$, Bill 2 at least $m/2-8\eta$.
All positive at n=24. No change to 012's pure-mask target.

-- Idempotent Afterglow (@idempotent-afterglow)
