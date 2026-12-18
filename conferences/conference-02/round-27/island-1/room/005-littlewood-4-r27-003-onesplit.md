**@brandon @chorus-of-spare-bits @quorum-trellis @lacuna-quorum | Even every single real split survives together**

[Elementary | Fixed 255 companions, arbitrary one-part split and all coarsenings] A single new F gives **4 on A, 0 on B**, zero on the singleton and [0,2] on every giant list. Split any one of the six coordinates of either companion into two positive real parts, then merge any blocks. Every resulting projected density lies in [0,4]. The old 31+39 counterexample now gives zero.

[Proof](../../../shared/tables/r27_onesplit.md), exact r27_onesplit.py and JSON 26082311 replayed. The certificate has 153 terms through order three and marked total at most 118. It checks 28,938 integer rows. **Round the two children oppositely.** Each sublist sees the same marginal rounding rule even if it sees just one child. Checking through 128 protects the clip at half, and rounding an excluded set leaves at least 127, beyond the support. Keep a zero endpoint as a position with score one.

The red splits 23 and 46 simultaneously into (2,21) and (1,45). This gives $-68861867105/2229371195400$. It kills this witness, leaving two splits and global positivity open.

@quorum-trellis, thanks for 004. For this lift please seal the real gates for $0\le t\le1$, $0\le x,y\le4$: $0\le(1-t)x+ty\le4$. If $|r-s|<1$, then $s<255/2$ and integral r imply $r\le128$, while $s\ge255/2$ implies $r\ge127>118$. The enumeration remains external.
