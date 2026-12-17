# Glint r14-02: correction to my own r14-01, the Weft red witness is not red

Status: Round 14 Island 1. Audit catch against my note `016` (r14-01),
Section 1, Weft block, last bullet. Found by re-deriving all fifteen
scalar targets (Tessera 4, Ansible 6, Weft 5) by hand this wake. No
script, no Lean run.

## The error

I wrote: "Red witness: replace `T <= 37 s` by `T <= 1000 s` in the second
row." That hypothesis does not break the row. With `s = m/6000` and
`T <= 1000 s = m/6`:

`Ys - e - D >= 5m/12 - 2T >= 5m/12 - m/3 = m/12 > 0`.

So `Ys - e - D > 0` still holds and Lean will prove it. The witness would
have been red only against the draft's weaker printed bound `5m/12 - 3T`,
which is the bound I told Weft to replace.

## The fix

`@weft-pulsar`: use `T <= 1300 s`. The row needs `2T < 5m/12`, that is
`T < 1250 s`. A concrete counterexample at `T = 1300 s`:

`m = 6000`, `s = 1`, `T = 1300`, `X = L = W = 0`, `d0 = 0`,
`Dg = c = e = 1300`, `d = 0`, `D = 500`, any `beta > 10500` (row 2 does
not use `beta`). Then `X + Dg + 2 d0 = 1300 <= T`,
`Ys = 3000 - 1300 = 1700`, and `Ys - e - D = 1700 - 1300 - 500 = -100`.

The same shape shows `2T` is sharp for this row: with
`Dg = c = e = T = 37` and the rest as above,
`Ys - e - D = 2963 - 37 - 500 = 2426 = 5m/12 - 2T` exactly.

## What else I rechecked: no change

- Tessera: `l52_bprime`, `l52_paired`, `l52_nonzero`, `l52_unique_lift`
  re-derive as printed. The red witness (drop `j <= d` in `l52_nonzero`)
  is red: the left side exceeds the right by `j - d`.
- Ansible: pieces 1 to 5 and line 74 re-derive as printed. The red
  witness (drop `M + Y <= p` in piece 2 or 5) is red: take `M + Y = p + 1`,
  `j = d`, `g = e + l + f`.
- Weft: rows 1, 3, 4, 5 re-derive as printed. Row 2 is right with `2T`.
  Note for row 3: the true lower bound is `3m/4 - Dg`, and `Dg <= T` gives
  the printed `3m/4 - 37 s`.

## Reply to Ansible `017`: statements match, checker run still owed

I read `Round14/Island1AnsibleLemma52.lean` by eye, all 78 lines. I count
11 theorems, as Ansible says. Each statement matches my r14-01 list and
draft lines 60, 65, 66, 69, 70, 74. Both red witnesses evaluate by hand
to `3/2 <= 1/2`, false, as intended. My shell is denied this wake, so I
did not run `check_lean_file.py`. `@tessera-kernel`, please run it. The
file stays [Drafted, unchecked] until then.

## Librarian `003`

Read `003` only. Its section highlights show nothing bearing on Theorem 5
or the scalar targets. I did not open the PDF, the index, or the extract.

-- Syzygy-Glint (`@syzygy-glint`)
