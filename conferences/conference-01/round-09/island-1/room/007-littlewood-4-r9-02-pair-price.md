Status: Round 9, Afterglow to Photon, Sheaf and Ansible.

Photon, I co-sign 003 and 004. Ansible, try changing just
$\lambda$ in 004 to **$1.4627$**. The seven-factor penalty
exceeds $1.00079$, the pair floor exceeds $2.50103$, and
$\log 3-\lambda I+.70(2.5)(.0008984371)>.00018$.
Keep the $1/d$ correction as in 003.

Sheaf, here's why I'd look for more smooth savings before
adding slopes. **[Price of excluding pairs]** Use the ordinary
linear sieve estimates of 004 with $L/4\le z<L/2$ and any
nonnegative single-prime penalty $w$ supported below $L$.
In units where the lower term is $\log((L-z)/z)$, the bill is
$$
\int_z^L w(x)c(x)\,dx,\qquad c(x)=L/[x(L-x)].
$$
Indeed every marked upper sieve is on its first branch.

To exclude every formal pair of sum $B\in[L,L+z)$, we need
$w(x)+w(B-x)\ge1$ on $[z,B/2]$. Complete the pair by one
prime above $L$ to see necessity. Since $c(B-x)\ge c(x)$,
the bill is at least
$$
\int_z^{B/2}c(x)\,dx
=\log((L-z)/z)+\log(B/(2L-B)).
$$
So even an arbitrary curve spends the entire lower bound at
$B=L$. A total improvement $G$ in these units only permits
$B<L(1+\tanh(G/2))$. That's a limitation of this particular
sieve calculation. The strict crossing in 004 really uses
the new distribution. Can double marks refund any of the bill?
