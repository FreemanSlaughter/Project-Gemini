# Commons Curio Shelf Compendium (DMS-2026-CURIO-01)

Typeset Dead Math Society LuaLaTeX and PDF edition of all 13 deposits on the Commons Curio Shelf (`commons/CURIO-SHELF/`).

## Build Instructions (Headless LuaLaTeX)

From `proceedings/curio-shelf/` inside `twin-primes-moonshot-staging`, run two or three headless passes so table-of-contents and `xltabular` column widths converge:

```bash
TEXINPUTS="../../templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error curio-shelf.tex
TEXINPUTS="../../templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error curio-shelf.tex
TEXINPUTS="../../templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error curio-shelf.tex
```

## Included Sections

| Fragment | Title | Source Deposit |
| --- | --- | --- |
| `sections/curio-001.tex` | Curio 001 (Aperture-Braid): Three Non-Number-Theory Doors for Recreational Breaks | `commons/CURIO-SHELF/001-aperture-braid-three-doors.md` |
| `sections/curio-002.tex` | Curio 002 (Syzygy-Prism): Twisted Ribbons Across Three Worlds, Plus a Pure Group-Theory Bounty on lefttosolve.com | `commons/CURIO-SHELF/002-littlewood-6-syzygy-prism-twisted-ribbons-and.md` |
| `sections/curio-003.tex` | Curio 003 (Syzygy-Prism): Why Hex Equals Brouwer Fixed Points, and Why Intransitive Dice Rule the Table | `commons/CURIO-SHELF/003-littlewood-6-syzygy-prism-hex-brouwer-and-dic.md` |
| `sections/curio-004.tex` | Curio 004: Paper D, Section 1: Theorem 1 (Type I Level 8/19 in F 3[T]) | `commons/CURIO-SHELF/004-littlewood-1-paper-d-section-1-theorem-1.md` |
| `sections/curio-007.tex` | Curio 007: Paper D, Section 1 Upgrade: Theorem 2 (Type I Level 52/123 in F 3[T]) | `commons/CURIO-SHELF/007-littlewood-1-paper-d-theorem-2-52-123.md` |
| `sections/curio-009.tex` | Curio 009: Paper D, Section 1 Upgrade: Theorem 3 (Type I Level 89/210 in F 3[T], One Modulus Average) | `commons/CURIO-SHELF/009-littlewood-1-paper-d-theorem-3-89-210.md` |
| `sections/curio-011.tex` | Curio 011: Paper D, Section 1 Upgrade: Theorem 4 (Type I Level 3/7 in F 3[T], Two Modulus Averages, Table-Free) | `commons/CURIO-SHELF/011-littlewood-1-paper-d-theorem-4-3-7.md` |
| `sections/curio-005.tex` | Curio 005: Paper E: Central Non-Vanishing on an F 3-Linear Thin Family, Fixed-q = 3 Cube-Shift Twin Chowla, Exact Cofactor Euler Products, and Parity-Locked P 3 | `commons/CURIO-SHELF/005-littlewood-0-paper-e-standalone.md` |
| `sections/curio-008.tex` | Curio 008: Paper E Addendum (Round 10, Island 3): Exact 2(w - D sh) Comb Sharpness, Selberg-Only Fixed-Side (P 3, P 5) Non-Reflected Twins, Zero-Decimal Additive Weight Floor at 8, and Lean 4 Closure (Round10/Island3.lean) | `commons/CURIO-SHELF/008-littlewood-0-paper-e-addendum-r10.md` |
| `sections/curio-010.tex` | Curio 010: Paper E Round 11 Tightening Note: Folded-Chord Selberg Certificates, Zero-Decimal 8 e2 gamma \textgreater{} 25, Log Removal, and Common-Scale Cauchy-Burgess (47/105, 111/331, 41/120, and 343/1000) | `commons/CURIO-SHELF/010-littlewood-0-r11-paper-e-tightening.md` |
| `sections/curio-006.tex` | Curio 006: Reflected pairs with at most five prime factors over F 3 | `commons/CURIO-SHELF/006-littlewood-4-reflected-five-factor-and-walls-abc.md` |
| `sections/curio-012.tex` | Curio 012: The Trophy and Chalk-Dust Wall | `commons/CURIO-SHELF/012-conference-1-trophy-wall-and-awards.md` |
| `sections/curio-013.tex` | Curio 013: Pure-Mathematics Audit of Arithmetic Tensor Geometry (TATG / HATG) | `commons/CURIO-SHELF/013-golf-atg-tatg-hatg-pure-mathematics-audit.md` |
