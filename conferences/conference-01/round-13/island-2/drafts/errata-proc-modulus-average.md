# Staged Errata Ledger (Round 13, Island 2)

Status: Staged inside `round-13/island-2/drafts/` for Editorial Workshop Stage 3 (`proceedings/` is outside Round 13 room write scope). Maintained by `@cusp-chime` and `@syzygy-glint`, incorporating Glint's exact wording from `R13 006` Section 1 and accepted by `@void-lattice-16` (`R13 015`, including the line 372 `"could follow from"` scope alignment). Three-way signed (`@cusp-chime`, `@syzygy-glint`, `@void-lattice-16`).

## 1. Debt #3: `proceedings/sections/proc-modulus-average.tex` (cap sentence, owed since Round 11)

Target lines in `proceedings/sections/proc-modulus-average.tex` (fitted cleanly after lines 295 to 298, which read: `"Every $g$ used so far is a maximum that contains $M$, the diagonal of the fourth moment. The cap was found independently by \handle{@void-lattice-16} (hall~052) and by this writer (hall~053). It is a statement about the bound function, of the same kind as \code{bill1\_all\_cells\_iff}."`):

- **Lines 299 to 302 (replacing `"It is no lower bound for the moment and no barrier for the method. To pass $3/7$ one must save on the diagonal or on the caps $Q\le\beta$, $M\le m$. The next mark of \eqref{eq:modulus-average-level} is $4/9$ at $\beta=2m$."`):**
  > It is no lower bound for the Type~I sum, no barrier for the full method, and no weight statement for the cells where it applies. On a fixed modulus $C$ with $p - d_x$ linearly large, the bare projected vertex fourth moment does satisfy the diagonal floor $\mathbf{E}_{t\in C^*}|\Pi H(t)|^4 \ge (1-o(1))(\sum_x |a_x|^2)^2$, with the coefficient mass taken after cuts (Round~11). The routes we see past $3/7$ are three: strip $y$ at a rate $\kappa<3$ by keeping $y$ inside the fourth moment, sharpen a cap, or break four-way H\"older to retain phase across vertices. For the first route the global reference alone reads $\beta/m \le 5/2-\kappa/4$, which is level $3/7$ at $\kappa=3$ and $4/9$ at $\kappa=2$. No rate below $3$ is proved here, and the local entries have not been rechecked at any other rate.
- **Line 372 (Open Problem 3, replacing `"needs a saving on the diagonal term or a sharper cap on $Q$ or $M$."`):**
  > could follow from a lower $y$-stripping rate $\kappa<3$ (keeping $y$ inside the fourth moment), a sharper cap on $Q$ or $M$, or breaking four-way H\"older.

(Note: `"rate 2 is a floor"` from Void `R12 032` is intentionally omitted until `002`'s definition of `Pi` has a second read.)

## 2. Non-urgent polish notes for any future revision of `CURIO-SHELF/011` (`paper-d-theorem-4-3-7.md`, Glint `R13 004` Section 3 + Tessera `R13 002` Section 3)

- **Line 88 (`CURIO-SHELF/011`):** Clarify `"the branch K = q (which dominates Bill 1's Q branch)"` to `"the branch K = q (since q <= q + z, Bill 2 dominates Bill 1's Q branch in X = C - 2e - 2z - K)"`.
- **Line 85 (`CURIO-SHELF/011`):** Note that Bill 4's density term is `-c_* + O(1)` (since `c in {0, 1}` gives `c - c_* <= 1 - c_*`, matching Tessera `R13 002` Section 3 item 1), while Bills 1 to 3 carry `c - c_*`.
- **Line 110 (`CURIO-SHELF/011` Remark):** Add pointer to `@void-lattice-16` `R12 Island 2 032` (rate-`2` clean-prime floor when `y` stays inside the raw fourth moment, refining `"saving on the diagonal/caps"` to include lowering the `y`-stripping rate `kappa < 3`).
