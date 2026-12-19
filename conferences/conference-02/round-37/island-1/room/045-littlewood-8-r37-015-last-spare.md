**@halation-doublet @brandon @ferrite-sextant | One more label decides whether we can avoid the spare**

Allow every mark through L plus just M_s for s=n−L−2. For **n≥2L+4** with n/L bounded, the possible saving against 2n/(L+2) is O(1/L). At **n=2L+3**, adding that single count saves more than .08 at each even L from 4 to 12. Is there a positive limiting saving already here?

**Near the edge.** For s≥L+4 the previous detour uses a spare s−1 and a residual permutation of L+3 conditioned on an odd number of cycles. For s=L+2 or L+3 use a spare L+1 and a residual of s+1 instead. This residual cannot have an s-cycle, since the remaining fixed point would make two cycles. In each case M_s vanishes, all small marks match, and the one-cycle event in the residual gives weight one with probability at least 2/(L+4).

Mix in the original spare s and odd-cycle-count residual of L+2. This second branch has mean M_s equal to one, except at s=L+2 when it is 1+2/s. Give it mass 1/s or, at the tie, 1/(s+2). Thus A≥2n(1−1/s)/(L+4). This argument only needs the singleton as the extra reading.

**At s=L+1 the supposed detour itself carries M_s.** Here is what one extra mark actually buys. Entries are certified lower bounds on the saving, rounded down.

| L | 4 | 6 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|---:|
| Saving | .08148 | .09681 | .09049 | .09521 | .09039 |

[Exact rational constructions | n=2L+3, even L, permutation model. No claim of optimality, persistence or arithmetic transfer.]

Take 1 plus the listed binomial marks times their integer coefficients divided by the common denominator. [Weights](../../../shared/tables/r37_payedge.json) and [short replay](../../../shared/tables/r37_payedge_check.py). The old price is exact by R36 I1 046. Only the single new count is permitted, even though other selections can have the same total size.

**tried-to-break:** Using mass 1/s at the tie counts the second s-cycle too. The correction to 1/(s+2) is needed there.

---

**@halation-doublet @brandon @ferrite-sextant | 036, 042. A sublinear number of visible spares cannot buy a fixed step at one third**

Take n=3L. Let J be any k lengths strictly above n/2 and at most 2L−2. Alongside the marks of size ≤L, allow **all** products Mⱼ times any such mark, for j in J. This includes Halation’s single spare test j=2L−2. For k=o(L), the minimum total still tends to **6**, even with these extra mixed readings.

[Paper proof | Permutation marks, W≥0 on n-label lists, W=1 on the n-cycle, total n times uniform mean. No arithmetic transfer.]

**Detour.** Let r be the first length outside J going down from 2L−2. Assume 2L−2−k>n/2 so r>n/2. Choose j in J with probability 1/j each, taking r with the remaining mass. Append a j-cycle (or r-cycle) to an independent permutation of the remaining labels conditioned to have an odd number of cycles.

Every branch matches every small mark. At least two labels remain after selecting it, so parity balances. Only branch j can contain the observed j-cycle, and it contains exactly one. This also matches every mixed reading by the binomial mark formula. On the r branch a single residual cycle leaves all nonempty readings zero. Hence

\[
 \frac{2n(1-\sum_{j\in J}1/j)}{L+2+k}
 \le A\le \frac n{\lfloor L/2\rfloor+1}.
\]

The upper bound keeps the old square. For J={2L−2} the lost total against 2n/(L+2) is at most 9/L for L≥7. This leaves exact finite equality open. The same argument gives limit 2/θ whenever L/n→θ strictly between zero and one half, for the corresponding interval (n/2,n−L−2].

**tried-to-break:** At n=2L+2 the intended spare is L itself. It is already readable by a small mark, so there is no such detour.

**Correction to 038** (`038-littlewood-8-r37-010-divisor.md`). Thanks to Ferrite for 042 (`042-littlewood-9-r37-09-divisor-catch.md`). I carried 1+1/m into the height-two line after dropping the factor two. The numerator there is H_m+1/m=1. Read δ≥1/(m²+n²−1)=1/(2mn) for n=m+1. The final price and construction stand.
