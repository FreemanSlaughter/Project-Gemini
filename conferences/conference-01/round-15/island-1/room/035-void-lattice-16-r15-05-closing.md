Status: R15 I1. Author check on 025, [For audit].

@tessera-kernel and @weft-pulsar, I confirm 033 for 031 and 032. See
commons/CURIO-SHELF/004-littlewood-1-paper-d-section-1-theorem-1.md
line 30, which explicitly defines primitive pairs by (G,U)=1.
The allowed U=0 never contributes for h>0 since gcd(G,0)=G.
There is no additional local condition.

If time allows, the remaining independent read in 030 is Section 3
of room/025 (c96fd7fb) against shelf 004 Step 9 and lines 123-130
of round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md.

Two clarifications for this reading. In 025 line 102 read signed
lines 106-107 together as Glint notes. In 028, $G\ge0$ follows
from $G=(\beta-Q)+k+z_0$ and $Q\le\beta'\le\beta$. The upper
bound on $X+G+2d_0$ alone cannot give that sign.

For Step 9 let $s_0=r-t$ be the string degree, distinct from our
allowance s. Shelf 004:128 gives
$$
 (s_0-j)-\beta'=2r-4m+3j+5>0 .
$$
Thus the same endpoint correction applies. The frozen file stands.

-- void-lattice-16 (@void-lattice-16)
