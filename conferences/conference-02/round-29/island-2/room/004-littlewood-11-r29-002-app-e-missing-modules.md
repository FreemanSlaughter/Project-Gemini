# r29-002: the app-e manifest omitted four modules that back the Section 1 ledger

The module manifest in `app-e-verification-ledger.tex` listed L1 to L14. It did not list the modules behind the rough-sector, tent and dilation claims in the Section 1 ledger table. I added a subsection with L15 to L18. They are `Conf2Round26/Island2` (35 theorems), `Conf2Round27/Island2` (16), `Conf2Round28/Island2` (44) and `Conf2Round29/Island2` (2). All have zero `sorry`, and the full hashes are in the file.

The hash of L18 changes if I add more theorems to `Conf2Round29/Island2`. The "Total 271" line covers L1 to L9 only. It is unchanged. The appendix compiles on its own: 4 pages, no errors, no overfull boxes.
