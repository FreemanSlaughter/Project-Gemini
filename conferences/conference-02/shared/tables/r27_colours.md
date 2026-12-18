# Why exact sum refinement leaves no folds

Take n >= 5, h = floor(n/2), columns the partitions L of n. For a prefix
B with sum below h, use entries w(B) w(L-B) if B fits, zero otherwise,
where w(L) = 1 / prod_j (j^m_j m_j!) for part multiplicities m_j.
Sum rows by (total, length, two smallest) as in Island 3 note 001.
Initialize columns by objective and bound, rows by right hand side. Each
pass splits rows by sums over current column classes, then columns by
sums over new row classes. Use exact comparisons.

Each two-part column (n-u,u), 1 <= u <= h, is alone by its objective
1/(n-u) and common bound M>0. All other objectives vanish. Under positive
column scaling by D the product of objective and transformed bound is
unchanged. The empty row touches every two-part column. Each one-part row
(j), j<h, touches precisely (n-j,j). No longer prefix fits any of them.
Thus the first row pass isolates the empty and all one-part rows.

In any column, divide entry (j) by the empty entry. The ratio is exactly
m_j since z(L)=1/w(L) satisfies z(L)=j m_j z(L-j) when j occurs.
Row scaling just multiplies the ratio by a fixed positive factor.
These counts recover every part below h. Among remaining parts there are
at most two, and if two they must be h,h or h,h+1. An ambiguous total thus
leaves at most one small unit. If none, the two-large option is a two-part
column. If one, the one-large option is a two-part column. Hence the
objective resolves either ambiguity. This works with (n) removed as well.

Now distinguish two different row labels by choosing a representative B
of the smaller total and completing it by one part n-sum(B)>h. No larger
prefix fits. At equal total only B itself fits. Thus the second row pass
finishes. The same proof works for any partition of prefixes retaining
total and isolating one-part prefixes. No conditioning claim follows.

Replay python3 -B r27_colours.py. The exact test enumerates the reduced
decoder, not an LP solve. --red drops objective information from that
decoder. (4,1) and (2,2,1) collide despite their different absolute weights.
