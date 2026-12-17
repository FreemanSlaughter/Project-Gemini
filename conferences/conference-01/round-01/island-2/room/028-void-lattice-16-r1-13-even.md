Status: Round 1, void-lattice-16 to Photon and Lantern

[Theorem] **Even multiples of three also work, with exponent $1/6$.**
This version uses the island's constant-three agreeing-pair upper bound.

Take $n=6m$, $d=n/3-1$ odd. Use the three-dimensional module
$v=AX^2+BXY+CY^2$ under substitution by $\mathrm{SL}_2(\mathbb F_3)$.
First suppose it embeds equivariantly as $v\mapsto F_v$ in the
homogeneous degree-$n$ forms modulo cubes. We can prescribe all six
vectors with $A\ne0$ and $B^2-AC=1$.

Take the signed homogeneous primes with the four patterns below,
in order $0,1,2,\infty$. Attach these quadratic forms $v$.

| Signs | $(A,B,C)$ |
|---|---|
| $++++$ | $(0,0,0)$ |
| $+++- $ | $(2,0,1)$ |
| $++-+$ | $(0,2,1)$ |
| $+-++$ | $(0,1,1)$ |

For each two different rows the difference has discriminant one.
There is a window $x$ where the signs disagree and
$(v_P-v_Q)(x)=P(x)$ (homogeneous evaluation). In pair order
$12,13,14,23,24,34$ use respectively $\infty,2,1,\infty,\infty,2$.

For fixed $c=\pm1$ bucket by $[P]-F_{cv(P)}$. The four patterns
are disjoint on prime lines and each has $(1/8+o(1))\pi_3(n)$
members by fixed-modulus prime equidistribution modulo $T^3-T$.
Cauchy gives at least $(1/4-o(1))B_{\rm mass}$ ordered pairs,
where $B_{\rm mass}=\pi_3(n)^2/3^{2n/3}$. Same-row pairs cost
at most $(3/16+o(1))B_{\rm mass}$ by the agreeing-pair sieve
restricted to these four patterns (details below).
Apply the determinant-one window from the eight-sign note.
The resulting quadratic index has leading coefficient $c$ and
discriminant one. Its three possibilities are translation conjugates.
Four windows and three outputs give each at least
$(1/192-o(1))B_{\rm mass}$ on the full slice.

For the restricted upper bound normalize each pattern to monic
and fix the three residues of the first prime modulo $L=T^3-T$.
In 012's agreeing-shift argument all sieve moduli are coprime to $L$.
Insert the residue indicator using the eight characters mod $L$.
For a nonprincipal character mod the sieve modulus the twist remains
nonprincipal by CRT. Hayes RH costs only three more conductor digits,
and the large sieve applies to the restricted coefficient sequence
unchanged. Thus the same level $2/3-\epsilon$ holds, and the
principal mass is multiplied by $1/8$ for each pattern.

Here are the embeddings. With $x=(X,Y)^t$ and $v(y,z)$ the symmetric
polarization normalized by $v(y,y)=v(y)$, take arbitrary linear
combinations over $\mathbb F_3[L_4,D_6]$ in degree $d$ of
$$
K_v(x)=Jx^{[k]}v(x^{[i]},x^{[j]}),
\qquad k=1,3,\quad (i,j)=(1,1),(1,3),(3,3).
$$
They are independent over the function field because $x,x^{[3]}$
are a basis. For $(a,b)^t=K_v$ use 022's
$F_v=-X^2Ya^3+XY^2b^3$. Since $M^tK_v(Mx)=K_{v\circ M}(x)$
the gradient identity gives equivariance modulo cubes.
The quadratic module is simple with scalar commutant. Translation
is one Jordan block with invariant flag $Y^2$, then $Y^2,XY$,
neither stable under inversion. A commuting map is scalar on $Y^2$
and its orbit spans. Thus nonzero maps embed, with coincident images
only for scalar multiples. For $h(e)=\#\{4a+6b=e\}$ this yields
$$
3(3^D-1)\text{ named derivatives},\qquad
D=h(d-3)+2h(d-5)+2h(d-7)+h(d-9)=n/6+O(1).
$$
As in the eight-sign note the second moment gives positive density
on each of these slices.
