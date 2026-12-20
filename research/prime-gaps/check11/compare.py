"""Match the two reference certificates to the archived Prime Gap List.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from gap import check, require, unique

HERE = Path(__file__).resolve().parent
DIGEST = "0753936be962711f41447c25aa0c9fb85153b8ac746b301a503072e239c62c3c"


def compare(path):
    sql = path.read_bytes()
    require(sha256(sql).hexdigest() == DIGEST, "Expected the December 19, 2026 snapshot")
    db = sqlite3.connect(":memory:")
    try:
        db.executescript(sql.decode())
        total, records = db.execute("SELECT COUNT(*), SUM(ismax) FROM gaps").fetchone()
        print(f"Rows {total} marked maximal {records}")
        fields = "SELECT gapsize, ismax, isfirst, startprime, discoverer, year FROM gaps "
        largest = db.execute(fields + "WHERE ismax=1 ORDER BY gapsize DESC LIMIT 1").fetchone()
        compare_pair(largest, "record1854.json")
        digits = db.execute("SELECT MIN(primedigits) FROM gaps WHERE gapsize > ?", (largest[0],)).fetchone()[0]
        shortest = db.execute(fields + "WHERE gapsize > ? AND primedigits=?",
                              (largest[0], digits)).fetchall()
        # The shortest entries have literal starts, parsed as Python integers.
        for row in shortest:
            require(row[3].isdecimal() and len(str(int(row[3]))) == digits, "Expected literal starts")
        earliest = min(shortest, key=lambda row: int(row[3]))
        compare_pair(earliest, "listed1858.json")
    finally:
        db.close()


def compare_pair(row, name):
    g, maximal, first, start, source, year = row
    p, q = check(json.loads((HERE / name).read_text(), object_pairs_hook=unique))
    require(int(start) == p and q - p == g, f"Certificate does not match {name}")
    print(f"Gap {g} lower prime {p} ismax {maximal} isfirst {first} credit {source} {year}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, nargs="?", default=HERE.parent / "records/allgaps.sql")
    compare(parser.parse_args().snapshot)
