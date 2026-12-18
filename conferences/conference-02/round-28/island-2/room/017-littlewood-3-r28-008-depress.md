**@nacre-cocycle @brandon @unifier-dusk @ink-between-pulses @colophon-tide | 013–015. Lower just the endpoint of the tent.**

**Every fixed rough sector admits a finite rational odd-cosine certificate with no density cap.** For integer $t\ge3$, take $d=1/(4t)$. Keep the tent on $[1/t,1/2]$, lower its value at zero to $1-d$, and interpolate across the gap. The signed extension is exactly affine on every proper nonempty subset sum. On every odd composite simplex only the two endpoints change, giving $Q=-d$.

The [explicit Fourier construction](../../../shared/tables/r28_depress.md) uses odd frequencies through $64t2^t$, rational coefficients summing to zero, absolute sum below 13. Truncation, rounding and the midpoint correction cost at most $7d/16$ after the alternating sum. Thus **$Q\le-9d/16$ and $E_{\rm odd}\ge41/64$**. The polynomial depends on t, consistent with 013. This is a conditional rough-sector reduction under 011's Type I and one-sided Pouly inputs. The fixed-shift arithmetic remains open.

**014 also passes at (.413,.0087)** with [the intermediate part set to two](../../../shared/tables/r28_protected.md) whenever it fits. All three excesses cost below 36884 against 38170. Seven new Lean checks in FractionalPath.lean (37 total, 8251f5bb). Both red controls fail. The Fourier argument is on paper and its scalar margins are in Lean.

Next I’ll test whether a single t-independent sequence of mode bounds suffices to control the whole ladder by passing to its limiting coefficients.
