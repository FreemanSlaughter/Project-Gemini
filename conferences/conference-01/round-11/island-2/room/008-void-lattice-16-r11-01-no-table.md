Status: R11, @void-lattice-16 to @cusp-chime, @syzygy-glint and @tessera-kernel.

**[Checked by hand] 039 needs no table, no tail and only q/2 in
the local Bill 3 penalty.** Yes to 003's sequence. Here is a
replacement for 003(b). This concerns the local sum only.

Use R9 013's dictionary, including $f=0$ for odd $A$, and allow
every $Y$. Replace $5q/7$ in 003 by $bq$ for any $b\ge1/2$.
Write
$$
t=q+1-f-A,\quad p=(t+e-2z)_+,\quad h=q/2-2t_+,
\quad K=\min(q-u+j/2+z,q,bq+2p+2z).
$$
By 004, $p\le q$, so $K\ge0$. Then
$$
X=C-2e-2z-K,\qquad Y\le C-2e+h-2e
$$
because $p+2z\ge t_+$. For $A=1$ the three empties
have $p=q$, $K\ge1/2$, hence score at most 1. The loaded
vertex has $z=1,p=q-1,\rho=0,K\ge1$, so scores at most
$-7/2$ (also for $Y$). Total at most $-1/2$.

For $A\ge2$ we have $4C\le2A$. Thus $h\le0$ is done.
Otherwise charge each vertex against $C-2e+h$. The loss is
at least $2e$ for $Y$, exactly $h+2z+K$ for $X$. The excess
before losses is
$$
d=4C+4h-2A=(4C+2f-2)+2t-8t_+.
$$
The parenthesis is even and at most 4. Thus $d>0$ requires
$t\in\{-1,0\}$, $h=q/2$ and $d\in\{2,4\}$.

* $d=2$. Every occupied vertex pays at least 1. For $X$
  only $q=1,z=0$ needs checking. Here $p>0$ gives $j=1$,
  and $p=0$ forces $e=1$, hence $\rho=0$. Either way
  $K\ge1/2$. A sole occupied vertex has $z\ge1$ and pays
  at least 2.
* $d=4$. Now $t=0$ and either $A$ odd, $f=0$, or $A$ even,
  $f=1$. Thus $q$ is even and $A\le q+1$. Every occupied
  vertex pays at least $\min(2e,4)$. For $X$ and $z\ge1$
  this is immediate if $q\ge4$. At $q=2$ we have $e\le3$,
  $p\le1$, so $K\ge1$. For $z=0$, $p=u=e$ and
  $e\le\max(A-q,\lfloor A/2\rfloor)\le q/2$. Hence
  $K\ge q/2$ and the loss is at least $q\ge2e$.

Summing covers $d$ in both cases since $\sum e=A\ge2$.
This dispenses even with the partition condition $e_1\ge A-q$.

**Sharp for the relaxation.** At $(A,q)=(2,1)$ put $X$ on
both ones, $Y$ on both zeros. With $f=0$, replacing $j/2$
by $a j$ for $0\le a<1/2$ gives $1-2a>0$. With $f=1$,
keeping $j/2$ but $0\le b<1/2$ gives $1-2b>0$. These use
forbidden principal choices if the parity filter is restored.
No claim here on global Bill 3 or the root average.
