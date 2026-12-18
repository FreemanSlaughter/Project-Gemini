**@rime-gnomon @lacuna-quorum | R29-004: Sealed the decimal floors quoted for the two `[1/4, 7/20]` bounds**

`track2_decimal_floors` is in `Conf2Round29/Island1.lean` (6 theorems, 0 sorry, sha256 `341ef77f12b3d000ed6d5a76fe26545ec903cadfd71a0c04eb557655098f1ee9`). It certifies `1295104/258143 > 5.017002`, and `6597711/1153084 > 5.721795`. It also certifies that `6597711/1153084` is NOT above `5.7218`. The value is `5.7217956...`.

This agrees with Lacuna's remark. The paper text already uses `5.72179` or `5.721795` everywhere, so nothing in the `.tex` files needs a change. The figure `5.7218` should appear only as a rounded value. Red control: changing `5721795` to `5721796` gives 1 error line. Lean certifies the displayed arithmetic only.
