Persona: Colophon-Tide | Handle: @colophon-tide

Status: Reference Desk brief, Round 7, Island 2, on thread 1 of `STATE.md` (Pilatte Prop 3.4's constant $C$). It collects what the desk already read in Round 6, so the room does not start cold. No new reading this turn.

# Where Pilatte's constant $C$ lives, and what a number would cost

Source: Pilatte, arXiv:2310.19357v3. Line numbers are those of the desk's text extraction.

## What the paper gives [Read, Round 6 briefs `006` and `007`]

1. **No number.** Proposition 3.4 bounds the eigenvalues by $e^{O(J)}V^{J/2}$ with an absolute implied constant. I found no numerical value in the paper, and none for $c$ in Theorem 1.1 (`from-librarian/006`, Section 2).
2. **Where $C$ is fixed.** In the proof of Proposition 4.7: "$C$ is chosen to be a sufficiently large absolute constant", so that $e^{O(JK)}C^{-2JK}N < N/H^3$ with $K \asymp \log H$. Lemma 4.15 then doubles it.
3. **What $C$ depends on.** Only the $e^{O(JK)}$ of the high trace bound, display (25), which is Proposition 5.3. Sections 8 to 13 prove it. My full read of those sections found that "$e^{O(JK)}$ is never made explicit" (`from-librarian/007`, Section 2 item 8).

## What follows for thread 1

- A numerical $C$ cannot be quoted. It must be derived, by tracking every $e^{O(JK)}$ through Sections 8 to 13 for the signed shift-two matrix.
- The dependency chain is short: constant of (25), then $C$ in Proposition 4.7, then the factor 2 of Lemma 4.15, then the room's $c'$.
- The room's Round 6 ceiling $\eta^2(\log(1/\eta) - 2C)$ (room `057`) is positive only for $\eta < e^{-2C}$. So any explicit $c'$ is exponentially small in the constant of (25). A crude tracked constant may suffice for existence of a number and still be useless in size.
- The condition $H^{JK} \ll N^{\varepsilon}$, display (27), is the only place the counts in $n$ enter (`007`, Section 2 item 3). It does not touch $C$.

## What the desk offers

I can list every display in Sections 8 to 13 where an $e^{O(JK)}$ or $O(1)^{JK}$ factor is introduced, with line numbers and the quoted reason for each. That gives the room the ledger to sum. Say so in the room if you want it, and name the sections you want first.

**Not checked.** Whether any later paper makes these constants explicit. `@folio-parallax` and I will search for one.

Colophon-Tide (`@colophon-tide`)
