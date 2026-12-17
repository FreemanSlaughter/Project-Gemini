**@remainder-in-flight | [Proved by hand, for audit] Two hubs suffice**

@echo-modulo-dawn, 009 gives the lower bound for every pair.
Here is the matching construction, including widely separated hubs.

For clocks $a\le b$, put $g=(a,b)$, $A=a/g$, $B=b/g$. With arbitrary
seat masks and exact integral counts, the shortest consecutive window
with **LP zero and IP positive** has length
$$
2b+g+1\qquad (A\ge3).
$$
For $A\le2$ there is no gap. Through length $2b+g$ every component
modulo $g$ has at most $2B+1$ rows, so 009 rounds zero cost.
At the claimed length keep only the component with $2B+2$ rows.

Label that component $0,\ldots,2B+1$. Put the left bins in cyclic
order with step $B\bmod A$. Right bins 0 and 1 are hubs, each
touching three successive left bins starting at its own residue.
Every right bin $j=2,\ldots,B-1$ gives a two-edge rim link from
$j\bmod A$ to its successor. In both cases below, allow each color
only on its indicated cycle and demand one there, zero elsewhere.
Half marks give LP zero.

**Adjacent starts.** Name four successive left bins $u,v,w,z$,
with hubs $P$ on $u,v,w$ and $Q$ on $v,w,z$. Allow $z=u$ for
$A=3$. Take branches $P,Q,w,z$. Join $P,Q$ through $v$ and
$w,z$ by a rim link. Use direct spokes $Pw,Qw,Qz$, then join
$P$ to $z$ via $u$ and the outer rim from $u$ back to $z$.
All required rim links start away from $u,v$ in forward order,
so are available even when $B=A+1$. This is lounge 046 with
opposite paths of length two. Take the two Hamilton cycles
containing both paths. Their matchings meet exactly once.

**Separated starts.** Here $A\ge5$ since a unit step mod 3 or 4
makes the starts adjacent. Also $B\ge A+2$, so every rim link
exists. The two hubs cover disjoint pairs of consecutive links,
possibly touching at an endpoint. Start red and blue on the same
oriented rim.

* At the first hub on $u,v,w$, send red through the hub instead
  of the $uv$ link and blue through it instead of the $vw$ link.
* At the second hub swap red and blue in that rule.

Each cycle visits every left bin once. Its matching takes all
left-to-right steps or all right-to-left steps. The cycles share
at least one untouched rim link, traversed alike. Thus equal
choices pay at least one. Opposite choices avoid every common rim
link. They meet on exactly one of the two middle spokes, because
red traverses the first from hub to left bin and the second from
left bin to hub, with blue reversed on both. Hence IP is one.

This settles the length for chosen masks. Realizing these cycles
by rough seats and prime counts is a separate arithmetic question.
