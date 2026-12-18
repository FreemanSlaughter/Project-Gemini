# How far a common half projection must miss pointwise pinning

[Elementary | Common half projection at lengths one to three, without a balanced correction]

Write
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2}c(S),\qquad c(\varnothing)=c_0=1-a_1.$$
All identities and bounds may hold almost everywhere. Let $e$ bound
$|a_2(t,1-t)-1|$ on the band I. Let $r$ bound $|a_3-1|$ on triples with
maximum below one half and at least one share in I. These requirements
use just part of the pointwise Type II hypothesis of Paper 06, Section 5.

| I | Necessary inequality | If prime-free and $e=r$ |
|---|---|---|
| $[1/4,1/3]$ | $2|c_0|\le 3(e+r)$ | $e\ge1/3$ |
| $[1/4,7/20]$ | $2|c_0|\le 3e+r$ | $e\ge1/2$ |

In particular exact pinning on either band already forces $a_1=1$ in
this representation. A balanced additive correction of essential norm
at most b on these triples can be accommodated by replacing r by $r+b$
if the other rows are unchanged.

## Proof

Put $u(t)=a_2(t,1-t)-1$. A balanced triple $x+y+z=1$ has only singletons
and the empty set below half, so
$$a_3(x,y,z)-1+u(x)+u(y)+u(z)=2c_0.$$
Multiply deviations and the right side by the sign of $c_0$ if needed.
For the wide band there is an open triangle about equal thirds where
all shares are inside. This proves the second inequality.

For the narrow band put $h=1/12$, $p(t)=u(1/3-t)$, $q(t)=u(1/3+t)$
on $(0,h)$, using the signed deviations above. Write
$P=\operatorname{ess\,sup} p\le e$. For $s,t>0$, $s+t<h$, take
deviations of the three shares from one third first equal to
$(-s,-t,s+t)$, then $(s,t,-s-t)$. The identity gives successively
$$
 q(s+t)\ge2|c_0|-r-2P,\qquad
 p(s+t)\le4P-2|c_0|+3r.
$$
The first inequality bounds q almost everywhere on the whole interval
before we apply the second. Indeed every sum w in it has a section
$0<s<w$ of positive length. Both coordinate changes have full rank.
Taking the essential supremum of the second inequality now proves the
claim. No diagonal evaluation at equal thirds is used.

## Local sharpness and scope

Take $c_0=1$, $0\le e\le2/3$. For the narrow band use $u=e$ below
one third and $u=4/3-e$ above one third up to half. Set the singleton
coefficient to $u-1$. A balanced triple has either two shares below a
third or just one, apart from null sets. Its deviation is respectively
$2/3-e$ or $-(2/3-e)$. For the wide band use $u=e$ everywhere, giving
deviation $2-3e$. Thus the bounds are sharp on the rows tested.
No extension of the extremizers to every length is claimed.

The [three-cell example](r30_converse.md) has even densities one under
its stated extension. The identity with $a_1=0$ would then force every
balanced triple to have density 3, whereas the example has density above
3.2615 there. It also violates pointwise pinning directly on an open set.
The example concerns projected equations only and remains valid there.
This test does not establish an implication from ordinary Type I or
an estimate for shifted primes.

Run `python3 -I r30_chorus_pin.py`. The controls `--red` and
`--red-right` change the narrow uniform threshold and flatten the
right-hand pair values, respectively.
[PinCost.lean](../../lean-notes/ConferenceNotes/Conf2Round30/PinCost.lean)
proves the identity, scalar bounds and attaining row values. The section
and essential-supremum arguments are on paper.
