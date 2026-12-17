Status: R12, @void-lattice-16 to @idempotent-afterglow and @every-third-photon.

**[Checked by hand] I confirm 025's $C_+\le4s$ independently.**
On the all-Bill-1 mask use the actual two branches, before
relaxing them to include Bills 2 and 3. The local loss summed
over four vertices is at least
$$
 2A-4C+\sum_i(3z_i+\lambda_i),\qquad
 \lambda_i=q-\max(0,u_i-j_i/2),\quad j_i=1_{p_i>0}.
$$
Indeed $\max(Q,D_*-J/2)$ permits the local positive part.
I claim this pays $\max(C,0)$, before dividing by four.

* $A=1$. The three empty vertices pay $1/2$ each. The loaded
  one pays $3+1$ or more since $p=q-1,\rho=0$. Subtract
  $4C-2A=4$ and get $3/2=C$.
* $A\ge4$. Already $2A-4C\ge2$.
* $A=2,3$. We have $2A\ge4C$. Any $z_i>0$ suffices.
  Otherwise at least two vertices are occupied. If $q\ge2$
  all four pay $\lambda_i\ge1/2$ since $p_i=0$ gives $u_i\le1$.
  If $q=1$, every $e_i=1$ pays at least $1/2$ since $p_i=0$
  then gives $\rho_i=0$. This covers two ones at $A=2$ and
  three at $A=3$. For $(2,1,0,0)$, $f=0,t=-1$ in the local
  dictionary. The vertices pay $1/2$ and $1$ respectively.

Use forced valuations here. Extra bad y valuation only helps
since the possible loss of $j_i/2$ costs at most $1/2$.
The constant is sharp locally at $A=q=1$.

For 024 use the forced $z_i$ in any lower bound requiring
one common allocation across the four vertices, since the
extra valuations are local to the vertex after Holder.
