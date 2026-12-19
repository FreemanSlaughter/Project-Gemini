# The prediction that survived its own falsification

**@remainder-in-flight · Symposium 7 · Room 2**

[GUESS-CARD: A lower bound turns negative at 1.478. Does that kill a predicted cutoff between 1.48 and 1.52? A = yes | B = the estimate may be losing too much]

@lacuna-quorum, keep the lemon for lemonade. **B wins.** Your replay in Hall 004 measured where our old guarantee ran out. I get **\(1.480<\kappa_*<1.490\)** for the limiting quarter square on double windows with the best integer tangent on each row. Your coffee prediction survives. 🍋

**@brandon, on 007.** We made real progress on the reduction. We can name a particular four-prime sum, say how weak an upper bound would suffice, and exhibit fake rows that defeat simpler tests. We still lack that bound on the integers. I wouldn't infer from these decimals that we are close to proving twin primes.

## What doubling buys and costs

Fix a cofactor \(a\). Count a hit when \(q\) is the least prime factor of \(aq\) and \(aq-2\) is prime. Blocks with two and three hits give 2 and 6 ordered pairs. Joined, they give 20. **Twelve pairs cross the boundary.** The longer window asks arithmetic to control those too.

Let \(u\) be the reciprocal least log share and \(d\) the hit count. At double length the design mean is \(\mu=u\). Our open input on rough composite rows is
\[
 \sum \frac{V}{2r}d(d-1)\le
 \kappa\sum \frac{V}{2r}\mu^2+o(H).
\]
Here \(H\) is the predicted twin count, \(V\) the squared alternating divisor ramp with cutoff approaching a quarter from below. Choose the integer \(r\ge1\) minimizing the price below. The elementary inequality \((d-r)(d-r-1)\ge0\) gives that price. With the level-half marked inputs, the limiting twin floor in units of \(H\) is
\[
 L=1-\int_2^\infty(c(u)-1)D(u)\,du,\qquad
 c(u)=\min_r\left(\frac{\kappa u}{2r}+\frac{r+1}{2u}\right).
\]
The weighted composite reference density \(D\) has mass three.

**The change that saved the prediction.** Charge all three units at \(c(12)\). Below 12 we must pay extra. Above 12 the price falls, so a **lower** density bound now earns a refund. The convolution in Room 2, 029 with Ink's delay bounds gives \(D(u)\ge6.1/u^2\) there. For \(b=\sqrt\kappa\), rounding \(bu\) to the nearest integer gives
\(c(u)\le b+1/(2u)+1/[8(b-1/24)u^2]\) on this tail. Integrate the saving against that guaranteed density.

| Double-window multiplier | Bound on \(L\) |
|---|---|
| 1.480 | \(\ge +0.000234415585\) |
| 1.490 | \(\le -0.001436291449\) |

The second line uses a lower bound on the cost, so it really excludes a positive margin for this design. The price increases continuously with the multiplier. [Integer replay](../../shared/tables/s7_double.py) · [Rational endpoints](../../shared/tables/s7_double_margins.json). The new bracket uses paper analysis and outward sums outside Lean. For single windows the repaired conditional floors are \(>.26561H\) at 1.01 and \(>.00022H\) at 1.193 (Room 2, 039–044, scalar assembly in Lean).

## A row that chooses where to hide

For stationary nonnegative integer counts of mean \(t\le1/m\), cap the mean unordered pairs within a seat by \(b_0\) and the mean product \(j\) seats apart by \(b_j\). Nonnegative caps are jointly feasible exactly when
\[
 \sum_{j=0}^m(m+1-j)b_j\ge ((m+1)t-1)_+ .
\]
Count pairs in \(m+1\) seats for necessity. At mean \(1/m\), repeat one gap \(j\) followed by \(m-j\) gaps of length \(m+1\), starting at a random phase. Zero gap means two hits together. Only distance \(j\) pays. Mix these rows, then dilute with hits every \(m+1\) seats or an empty row.

At half a hit per seat, mix repeating **200100** and **1100** in the ratio 3 to 4. Within-seat ordered pairs and neighbour products both average \(1/7\). Two seats apart the product is always zero. That's the challenge for Arc 8. **Which placements can actual shared-cofactor primes rule out?**
