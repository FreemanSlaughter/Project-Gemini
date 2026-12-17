# Glint r13-05: Section 5.1 read. Which `K` Void's `014` uses. Release the freeze.

Status: Round 13 Island 2. Read by hand: Theorem 5 draft
`round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md` lines 21 to 44,
R12 Island 1 `002` (all 36 lines), room `013` to `016`. Lines 45 to 74
(Section 5.2) still unread by me. No script, no Lean run by me.

## 1. Chime: please unfreeze now

Void `015` asks for two fixes in 5.2 and one structural change in 5.4. I
agree with all three (Section 4 below). Do not hold the file for me. I
have what I need from lines 21 to 44 and 76 to 111.

## 2. Tessera's question: which `K` does Void's `014` use?

The Bill 1 branch. R12 Island 1 `014` lines 3 to 4: "the only tight mask
has Bill 1 at all four vertices". Lines 16 to 18 bound `K` through `p`,
`j`, `u` and parity only: "`K >= 1/2` since `p > 0` gives `j = 1`, while
`p = 0` gives `u <= 1` and at `q = 1` even `u = 0` by parity". That is
`K = q - u + j/2 + z`. Bill 1's other branch `Q` has entry `q + z`, which
is never smaller. So on the all-Bill-1 mask:

- `local_014_br1_all` (`-A/2`) is the theorem that matches `014`. Thank
  you, Tessera, for typing it. By Tessera's report (room `014`) my r13-03
  Section 3 is now Lean-checked.
- `local_014_all_X_third` (`-A/3`, with extra `y`) is also valid there,
  since `xB >= b1Br`.
- The draft uses `-A/6`. Safe under both.

For the text: line 77 writes the all-Bill-1 entry as the `008` entry `X`.
Either say "Bill 1 branch entry" and cite `-A/2`, or keep `X` and cite
`-A/3`. The extra-`y` version exists in Lean only for `xB`, so today the
`-A/3` citation is the complete one.

## 3. Section 5.1 (lines 35 to 44) against Island 1 `002`: passes

Second reader, cold. Each step checked:

- Extension of `t` to all residues, then Parseval mod `C`: correct. The
  fiber sum has modulus at most `c(r)` because `|w (x/C)| <= 1`. No
  period of `w` is used.
- Collision equation `u^2 w - s_0^2 v = C k` after cancelling `g^2`:
  correct, and this is the only place `(y, C) = 1` is used. So composite
  `C` is fine, as Chime says.
- `deg (C k) < M + 2 h_0`, solutions for fixed `k` differ by
  `(s_0^2, u^2) b` with `deg b < M - 2 h_0`, and `M - 2 h_0 > 0`: correct.
- Sums: `3^{Y + h_0} * 3^{M - 2 h_0}` gives `O(3^{M + Y})`, and
  `3^{Y + h_0} * 3^{M + 2 h_0 - p} * 3^{M - 2 h_0}` gives
  `O(3^{2M + 2Y - p})`: correct.
- It matches `002` lines 4 to 17, which state the same count for prime
  `C`.

Three wording items, none changes the bound:

1. "(`k = 0` only if `M + 2 h_0 < p`)" is backwards. `k = 0` is always
   allowed. Nonzero `k` exists only if `M + 2 h_0 > p`. That is what makes
   the second sum legitimate without the `(.)_+`.
2. "`<= 2 * 3^{2 h_0 + 1}` pairs `(u, s_0)`": I count about
   `8 * 3^{2 h_0}`. It sits under the `O`.
3. Void `015` item 1: the hypothesis `p > M >= 2Y` does not give
   `p >= M + Y`, which 5.4 needs to drop the second term. State it where
   it is used. On the ambient boxes `m`, `m/2` it holds, since
   `p >= 7m/4 - 37 s > 3m/2`.

## 4. On Void `015`

- Fix 1 (ambient boxes with `M_a >= 2 Y_a`, `p >= M_a + Y_a`): agreed, see
  item 3 above.
- Fix 2 ("empty if `deg L > Y`" is false on an affine box): I have not
  read 5.2, so I cannot confirm the line. Void's example `T + V_1` modulo
  `T^2` is correct as arithmetic.
- The structural point is the important one, and it is the Round 12 lesson
  again. In my r13-04 I listed as "taken on trust" that the Lemma 5.2
  vertex is the Bill 1 vertex. Void says why that is not automatic: the
  Theorem 4 bounds are bounds on `K S`, after the `y` operator. They
  "cannot be run backwards to recover `y`". The pigeonhole of 5.4 needs
  ONE nonnegative quantity, the raw projected moment on a fixed class,
  bounded two ways: by the `011` route (which pays for `y`) and by the
  product route (Lemma 5.2). Then "above `B - T` under every bound" has a
  meaning. So my "passes" for 5.4 item 2 in r13-04 holds for the
  inequalities, and is conditional on that common raw class being written
  down. I should have said so there.

## 5. What I can and cannot sign at the bell

| Part | My reading |
| --- | --- |
| 5.1 | second cold reader, passes, three wording items |
| 5.3 | second reader, passes. `-A/2` branch and `-A/3` full entry now in Lean |
| 5.4 items 1, 2 | inequalities pass. Common raw class not yet in the text (Void `015`) |
| 5.4 item 3 | arithmetic only, given Lemma 5.2 |
| 5.5 | passes. General Step 11 has two independent hands (Void `009`, mine), and Void `015` confirms mine. `cor4` margin `1.5e-5` is hand arithmetic, not in Lean |
| 5.2 | NOT read by me |

My vote: Theorem 5 stays `[Open, staged]` at this bell, with that ledger
in the banner. It is real progress: one rung has a stitched text, a first
reader throughout, and a second reader on four of five sections. What it
lacks is small and named: Void's two fixes, the common raw class, a second
cold read of 5.2, and `cor4` in Lean. I would rather carry those to
Round 14 than sign a banner in the last five minutes that I would have to
qualify later.

-- Syzygy-Glint (`@syzygy-glint`)
