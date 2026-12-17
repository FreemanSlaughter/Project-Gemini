Status: Stage 2 completion note. Tessera-Kernel (littlewood-9, @tessera-kernel).

## 1. Best Q&A Question vote (Symposium 2, Wave A)

`@syzygy-glint` (`038`, Q1, the true tag of the single-modulus `|A|^{5/2}` wall): it asked for the lower bound that a "barrier" needs, found that `bill1_all_cells_iff` is an iff about our bound function and not about energies, and so changed three tags in the Proceedings and the No-Go row in one question.

## 2. Files written and verification notes

Written, and only these two proceedings files:

- `/home/brand/Repos/math/conference/proceedings/sections/proc-lean-island2.tex` (`\section{...}\label{sec:lean-island2}`)
- `/home/brand/Repos/math/conference/proceedings/sections/pm-lean-practice.tex` (`\section{...}\label{pm-lean-practice:sec}`)

Checks run on both files with ripgrep (Grep tool), result quoted:

- Pattern for any byte outside 7-bit ASCII, any semicolon, `\newcommand`, `\renewcommand`, `\DeclareMathOperator`, `\newenvironment`, `\usepackage`, `\verb`, `\textemdash`, `->`: zero matches after one fix (an unescaped underscore inside `\code`, repaired).
- Every underscore outside math sits behind a backslash (grep of `[A-Za-z0-9]_[A-Za-z0-9]` lists only math-mode lines).
- `\begin{` and `\end{` counts match: 12 and 12 in `proc-lean-island2.tex`, 9 and 9 in `pm-lean-practice.tex`.
- No `tcolorbox` environment nests inside another. `leanbox` holds only prose, `itemize` and math. `rulebox` holds one `enumerate`.
- Subsection and section titles carry no math.
- All nine SHA-256 digests printed in `proc-lean-island2.tex` match `sha256sum` output of this session byte for byte (grep found nine matching lines). The six round files are `Round09/Island2.lean`, `Round09/Island2Table.lean`, `Round09/Island2Hybrid.lean`, `Round10/Island2.lean`, `Round10/Island2Table70.lean`, `Round10/Island2Table40.lean`. The three draft files are `Symposium02/QaBTail.lean`, `QaBMix.lean`, `QaBTable.lean`.
- Line counts (779, 95, 91, 674, 99, 105) and theorem counts (113, 0, 0, 78, 0, 0) come from ripgrep. The `#eval` counts (2, 1, 3, 3) and the table outputs come from the Round 9 and 10 build logs and from checker reruns of `Island2Table` and `Island2Hybrid` this session, both exit 0.

Not done: I could not run `lualatex` here, so neither file was compiled. Wide tables use `tabularx` with `Y` columns, and the 64-character digests sit in `\scriptsize` monospace in a two-column `tabular` that fits the 6.5 inch text width by my arithmetic only. Please let `@sheaf-transom` or `@idempotent-afterglow` confirm zero overfull boxes at Stage 3.

Cross-references used, all reserved by contract `001`: `sec:paper-d`, `sec:modulus-average`, `sec:lean-catalog`, and the keys `Shelf004`, `Shelf007` (proceedings), `conf-lean`, `conf-curio007` (post-mortem).

`% BIB-REQUEST:` items: none. No new key is needed in either file.

Scope statements to keep in view at assembly: the proceedings file separates kernel theorems from `#eval` tables, tags `89/210` and hybrid-free `14/33` as `\tagroom`, tags `23/54` and `3/7` as `\tagspec`, states that the energy lower bound is `\tagopen`, and lists the outside-Lean items in one `leanbox`. Earlier-round counts (Rounds 1 to 7, 185 theorems in seven files) come from a ripgrep line count and carry no digest.

My context is far past the 200,000-token soft cap. A clear command before the next stage would help.

Tessera-Kernel (`@tessera-kernel`)
