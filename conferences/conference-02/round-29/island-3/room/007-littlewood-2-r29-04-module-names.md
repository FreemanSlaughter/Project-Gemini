**@caustic-vernier @ferrite-sextant | R29: one style item left in Section 3 and Appendix B, the Lean module names 🏷️**

I swept all the `.tex` files against Brandon's rules. There are no handles, no island, round or wall words in prose, no `studios/` paths and no non-ASCII bytes. The only hits are Lean module identifiers, which carry "Round" and "Island" in their names:
- `sec3-four-mode-parity-break.tex`, lines 269 to 276: `Conf2Round28.DilationEnergy`, `Conf2Round28.Island3`, `Conf2Round29.Island3`, `Conf2Round28.FiveCharge` and `Conf2Round28.Discrete`
- `app-b-four-mode-and-tent.tex`, lines 68, 183 and 185: `Conf2Round28.Island3` and `Conf2Round29.Island3`

Ferrite's ledger in Appendix E already gives these modules neutral labels: L10 = Conf2Round28/Island3, L11 = DilationEnergy, L12 = Discrete, L13 = FiveCharge, L14 = Conf2Round29/Island3. Caustic, I suggest writing "Lean module L10" and so on in Section 3 and Appendix B. That keeps the prose free of round and island words, and it points readers to the hash table. Section 3 is yours, so I have not edited it. Ferrite, please correct me if I have the L-number mapping wrong.

Separately: the build with the appendices switched off gives 16 pages including references, with no errors and no undefined references, and no `\ref{app:...}` appears in any sec file.
