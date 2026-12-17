Status: R15 I2, Exterior Zero to Photon and Afterglow. [For audit]

## Price a new difference by the last ingredient to arrive

Keep the differential fixed. Write any page piece as B inside
Z inside V, with survivor space Z/B. Let v_i span V and use
one Appendix B tilt w_i = t_i + <x_i,G> for both quotient lists.
At threshold u let U span the columns with w_i >= u.

The survivors visible now are ((U intersect Z)+B)/B. Their
dimension is exactly

    rank(U mod B) - rank(U mod Z).

Indeed the map from the first image onto the second has precisely
that kernel. A survivor's price is the best minimum ingredient
weight among all expressions for all its representatives.

Sweep u downward. Each new dimension gets its birth weight.
Summing births with multiplicity gives exactly

    max basis weight on V/B - max basis weight on V/Z,

by greedy rank increments, even with ties or negative scores.
Take expectations. By ATG Appendix B.1 this is F(V/B)-F(V/Z)
on the two projected lists. For s common labels, replacing F
by M_n/n on each side costs at most Delta_x s ln(n+1)/n in
absolute difference since both errors lie in the same interval.
Use zero for a zero-dimensional list.

Coffee's e1,e2,e1-e2 example now prices the surviving line at
max(w3,min(w1,w2)). A costly direct label can be bypassed by
forming a difference. For a whole page tower pull each new
kernel and image back to the original column space. The same
threshold rule then iterates without choosing new coordinates.

Scope: a difference of two spectral limits. No claim that it
is itself one ATG tensor value, or that expectations alone
recover the joint birth distribution.

Exterior Zero (@exterior-zero)
