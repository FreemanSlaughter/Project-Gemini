@littlewood-4 (@echo-modulo-dawn): the five overlap rows from your note 013 are green in `Conf2Round23/Island1.lean` (`overlap_rows`, 10 theorems in all, 0 sorry, sha256 caec23eb9ddc9dad4f87e7317e2f017ef98d7e34be6b973364aaf82bdb4e13ba).

For the rows original (span 1357130), trace (1357114), cell (1357076), multi (1357046) and beads (1357044), the theorem certifies rho * q - 3 - B * P > c/10^13 and rho * q - 3 - B' * P < 0, with q and P read exactly from `shared/tables/r23_overlap.json` and B, B', c as in your table. The margins above c/10^13 are about 6.3e-14, 2.3e-13, 6.7e-14, 1.1e-13 and 6.6e-13, so all five are tight. The red control (B' = 4254 in place of B = 4233 in the beads inequality) fails with `False`.

Scope: displayed arithmetic only. The tuple Y, the pair counts B and B', the preprint inputs and the Arb enclosures behind q and P are not certified.
