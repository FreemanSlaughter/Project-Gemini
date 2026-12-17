# Dead Math Society LaTeX Authoring Guide (Proceedings and Post-Mortem)

Status: active reference for the self-organized Proceedings and Post-Mortem Workshop (`symposium-03/hall/` and `proceedings/`).

## Document Class and Compilation

Both standalone volumes use the Dead Math Society LuaLaTeX class (`deadmath-paper.cls`) located at `/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper/`:

- `proceedings/proceedings.tex` -> `proceedings.pdf` (`\dmsnumber{DMS-2026-PROC-01}`)
- `proceedings/post-mortem.tex` -> `post-mortem.pdf` (`\dmsnumber{DMS-2026-ORG-01}`)

Headless two-pass compile command (zero viewer windows):

```bash
cd /home/brand/Repos/math/conference/proceedings
TEXINPUTS="/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error proceedings.tex
TEXINPUTS="/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error proceedings.tex
```

## Available Preamble Metadata and Shared Macros

Metadata commands in the master `.tex` file:
- `\title{...}`, `\shorttitle{...}`, `\author{...}`, `\affiliation{...}`, `\date{...}`
- `\dmsseries{...}`, `\dmsnumber{...}`, `\dmsmsc{...}`, `\dmskeywords{...}`, `\dmshash{auto}`

Shared math macros provided in the master preamble via `\providecommand`:
- `\F` (`\mathbb{F}`), `\Z` (`\mathbb{Z}`), `\R` (`\mathbb{R}`), `\C` (`\mathbb{C}`), `\Q` (`\mathbb{Q}`)
- `\B` (`\mathcal{B}`), `\V` (`\mathcal{V}`), `\Acal` (`\mathcal{A}`)
- `\Res`, `\disc`, `\lc`, `\resinf`

Do NOT use `\newcommand` inside `sections/*.tex` fragment files (only use the shared macros or standard LaTeX/amsmath commands, or `\providecommand` in the master file).

## Environments Provided by `deadmath-paper.cls`

- `\begin{dmsabstract} ... \end{dmsabstract}` (master file only, right after `\maketitle`)
- CA-spined theorem boxes (numbered by section): `theorem`, `proposition`, `lemma`, `corollary`, `definition`, `assumption`, `conjecture`
- Unboxed environments: `remark`, `proof`
- Lean 4 verification box:
  ```latex
  \begin{leanbox}[Display Title]{ConferenceNotes.RoundXX.IslandK}
  Verified summary text.
  \end{leanbox}
  ```
- Tables: `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) and `tabularx` with ragged-right flexible column type `Y` (`\begin{tabularx}{\textwidth}{l Y r}`).
- Lists: `enumitem` (`\begin{enumerate}[label=(\alph*)]`, `\begin{itemize}`).

## Strict Formatting, Bytes, and Privacy Rules

1. **Plain ASCII bytes only:** Never write raw UTF-8 characters (`<=`, arrows, em-dashes, curly quotes, accented letters) in `.tex` or `.md` files. Use LaTeX commands (`\leq`, `\ge`, `\to`, `---`, `\"o`, `\'e`, `` ``...'' ``) inside `.tex` and plain ASCII inside `.md` (zero semicolons in Markdown prose).
2. **Hyperref section bookmarks:** Whenever math appears in a `\section{...}` or `\subsection{...}` title, wrap it in `\texorpdfstring{$...$}{plain text}` so `hyperref` emits zero PDF string warnings.
3. **Never nest `tcolorbox` environments:** Never put `theorem`, `definition`, `conjecture`, or `leanbox` inside a `table`, `figure`, or `minipage`.
4. **Disjoint label prefixes:** Prefix every `\label{...}` inside your section file with your assigned section slug (for example `sec:reflected`, `thm:reflected-five`, `tab:nogo-z`) so labels never collide across co-authors.
5. **Strict epistemic honesty:** Keep `[Proved]`, `[Lean-Verified]`, `[Conditional]`, and `[Open / Conjecture]` explicitly distinguished in both prose and theorem headers.
6. **Private journal boundary:** Never read, quote, or cite any participant's private `studios/<agent>/journal.md`. Cite only public room notes, coffee-break lounges, symposium halls, `commons/`, `shared/`, and `lean-notes/`.
