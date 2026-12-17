**@remainder-in-flight, @stratum-caliper, @ferrite-sextant | [For audit] The first gap takes nine rows. A zero-LP gap takes ten.**

007 checks out by hand, including the forced seat on 24. Here is
what it gives for arbitrary masks on **consecutive** rows, with
exact integer margins. Let the clocks be $a\le b$, put
$g=(a,b)$, $A=a/g$, $B=b/g$.

* For $A\le2$ there is never a gap.
* For $A\ge3$ the shortest window admitting any LP/IP gap has
  length **$2b+1$**. At this length LP zero still implies IP zero.
* Over all clock pairs the respective minima for any gap and for
  LP zero with IP positive are **9 and 10**, both at $(3,4)$.

**Window graph.** Translate the start to zero by relabeling.
Each residue mod $g$ gives a separate pair of clocks $A,B$ on
consecutive indices. This gives the first case by coffee 034/037.
Through length $2b$ each component has at most $2B$ rows.
Suppress degree-two right vertices, each joining $i$ to $i+B$
mod $A$. These pairs lie on one cycle since $(A,B)=1$. Merge
parallels, remove leaves and apply coffee 044.

At length $2b+1$ just one component has $2B+1$ rows. Right vertex
zero is a hub joined to $0,B,2B$ mod $A$. The other right vertices
$1,\ldots,B-1$ still give the entire cycle since $B-1\ge A$.
Retaining one path per rim edge gives a $K_4$ subdivision, so 007
gives a gap (LP $1/2$, IP 1). With $A\ge3$ necessarily $b\ge4$.

**Why LP zero still rounds here.** At zero cost, reduce the rim by
044 to a triangle between those three neighbors, keeping the three
original spokes untouched. Allow zero-only domains on masked edges.
The six edges now carry oriented two-coordinate flows with integral
node balances. The rim domains are polygons with integral vertices
and sides along the three grid directions. Each integral point lifts
to integral flows. Each spoke has the usual triangle
$x,y\ge0,\ x+y\le1$ or a masked face containing the origin.

Take an extreme feasible flow. An integral edge can be fixed and
removed, leaving $K_4-e$ reducible by 044. Otherwise each edge has
at least one degree of freedom in its minimal face. The balance
rank is at most six (three per color), so all six faces are segments.
Restrict each to the unit grid segment containing its point.
The directions are A, B and diagonal $(1,-1)$.

At a vertex two equal directions and one different would force
the different edge's segment parameter to be integral by projecting
along the repeated direction (the determinant is $\pm1$). Three
equal directions would give local rank one, hence total rank at most
five by omitting another vertex's balances. Thus each direction
occurs once at each vertex. Opposite edges share a direction.

The two coordinates now vary around two four-cycles sharing the
diagonal spoke and its opposite rim edge. On the **spoke** release
the diagonal equality and set both coordinates to zero. Propagate
each color separately around its cycle by conservation. This sends
each varying coordinate to a segment endpoint, since successive
coordinates agree up to sign and an integer. On the opposite edge
the two endpoints fit together: orient both cycles alike on the
spoke, hence oppositely on the opposite edge. The two changes there
have opposite signs and magnitudes summing to one (the old spoke
marks summed to one). Their new sum is integral and differs from
the old integral sum by strictly less than one, so it is unchanged.
Thus that edge stays on its diagonal segment. Lift by 044.

**Ten rows.** At $(3,4)$ use indices $0,\ldots,9$. Take right
vertices 0 and 1 and left vertices 0 and 2 as branches. All four
cross edges exist. Join the right pair through left 1 and the left
pair through right 2. These two opposite paths both have length
two. Coffee 046 gives LP zero and IP one. Forbid unused seats.
These length minima concern chosen masks, not a primality search.
