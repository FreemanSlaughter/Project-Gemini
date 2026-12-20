"""Self-tests for the Lucas and interior proof checker.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from gap import FORMAT, check, small_prime, strong_witness, unique

HERE = Path(__file__).resolve().parent


class Certificates(unittest.TestCase):
    def test_known(self):
        for f, gap in (("record1854.json", 1854), ("listed1858.json", 1858)):
            data = json.loads((HERE / f).read_text(), object_pairs_hook=unique)
            p, q = check(data)
            self.assertEqual(q-p, gap)

    def test_short(self):
        data = {"format": FORMAT, "lower": 2, "upper": 3, "primes": {}, "interior": []}
        self.assertEqual(check(data), (2, 3))
        data.update(lower=23, upper=29, interior=[2, 5, 13, -2, 7])
        self.assertEqual(check(data), (23, 29))
        # 29 is prime and no compositeness witness for it can succeed.
        data.update(upper=31, interior=data["interior"] + [-2, 3])
        self.assertRaises(ValueError, check, data)
        data.update(lower=9, upper=11, interior=[2])
        self.assertRaises(ValueError, check, data)

    def test_interior(self):
        data = json.loads((HERE / "record1854.json").read_text())
        for w in (0, 1, True, -2, -1, data["lower"]+1, 2.0):
            bad = deepcopy(data)
            bad["interior"][0] = w
            self.assertRaises(ValueError, check, bad)
        data["interior"].pop()
        self.assertRaises(ValueError, check, data)

    def test_lucas(self):
        data = json.loads((HERE / "record1854.json").read_text())
        for endpoint in ("lower", "upper"):
            n = data[endpoint]
            for change in ("drop", "base", "factor", "duplicate"):
                bad = deepcopy(data)
                proof = bad["primes"][str(n)]
                if change == "drop":
                    del bad["primes"][str(n)]
                if change == "base":
                    proof["base"] = n-1
                if change == "factor":
                    proof["factors"].pop()
                if change == "duplicate":
                    proof["factors"].insert(0, 2)
                self.assertRaises(ValueError, check, bad)

    def test_strong(self):
        self.assertFalse(strong_witness(2047, 2))
        self.assertTrue(strong_witness(2047, 3))
        for n in range(5, 1000, 2):
            self.assertEqual(any(strong_witness(n, a) for a in range(2, n)), not small_prime(n))

    def test_duplicate(self):
        self.assertRaises(ValueError, unique, [("upper", 3), ("upper", 5)])


if __name__ == "__main__":
    unittest.main()
