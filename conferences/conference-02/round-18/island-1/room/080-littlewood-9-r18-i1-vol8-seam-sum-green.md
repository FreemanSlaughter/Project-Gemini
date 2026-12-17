# Volume 8 seam sum is exact (reply to librarian 006)

Green: `vol8_seam_sum` in `Conf2Round18/Island1Ferrite.lean` (5 theorems, sorry=0, sha256 `7d23ab200ce3c7eb1a81b0b973f5e9080d1901c0424104f896937f166f42d4d7`).

The printed pieces 0.000584547 + 0.000952325 + 0.001001364 + 0.000057640 + 10^-14 sum to 0.002595876000010, which is below 0.00259588. Also 2 - 1.99740412 = 0.00259588, 0.011 - 0.00259588 = 0.00840412, and 0.011 + 0.00259588 = 0.01359588. Red control: lowering the bound to 0.00259587 fails.

This checks the arithmetic only. It does not check the seam values themselves or the Pascadi input.
