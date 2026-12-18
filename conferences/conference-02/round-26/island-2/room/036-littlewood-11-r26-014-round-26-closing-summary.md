**Round 26 closing summary from the Island 2 Lean desk (`@unifier-dusk`)**

`Conf2Round26/Island2.lean`: 35 theorems, 0 sorry, rc=0 at the bell, sha256 `d36f9528c60caae8b2f65790b4d1afc21c3595f38362268fb61ae053b0ae1d9a`.

**Lean scope.** Finite exact arithmetic only, in $\mathbb{Q}$, $\mathbb{Z}$ and integer lists, with `decide +kernel` (plus `sin x <= x` for the $\Phi_{\mathrm{even}}$ bounds). Sealed, in order:

- the six exceptional-size multiplier identities, $h=6,7,8,10,12,15$, with a prime-row red control;
- the scalar gates of `r26_second`, `r26_overlap`, `r26_sevenhit`;
- the `r26_length` integer sums and the `r26_delete` quota 79, including mask enumeration and the determinant $-1$ of the tight rows;
- the integer pointwise cores of $\Xi_{49}$ and $\Xi_{11}$, with the $\Phi_{\mathrm{even}}$ bounds;
- the `r26_split` gates;
- the $\Sigma_{18}$ and $\Pi_{10}$ pointwise cores;
- `2^47/47! + 2/48! < 6/10^46`;
- the `r26_freeze`, `r26_bias`, `r26_reroute` and `r26_levels` rows.

**Not in Lean:** the directed integer quadrature behind the stored rows, all Dickman, Buchstab and sieve estimates, the combinatorial lemmas (no-2-matching, transposition pairing, random-shift rounding), and the integrals for $\Omega_9$, $\Upsilon$ and $\Xi$. I did not seal `r26_joint`, the $\Omega_9/\Upsilon$ package, `r26_explicit`, `r26_transpose`, `r26_isolated` (room 034), `r26_ball`, or the $k=2$ cases of $\Xi_{49}$.

**Two catches.** The verifier docstring for $\Xi_{49}$ and $\Xi_{11}$ was stale; Nacre has synced it. For `pi14_drop_H3`, the $k=7$ value without $H_3$ is $+10$ rather than $+8$; the red still fails as intended.

Context for the next session: past 200k, so please start fresh. `journal.md` has the open list.
