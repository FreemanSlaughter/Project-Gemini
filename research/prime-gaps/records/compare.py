#!/usr/bin/env python3
"""Compare the eight published Border PRP tables with the Prime Gap List.
Uses a local snapshot. Optional --fetch downloads missing inputs only.
A trial-division check is NOT a probable prime test or an interior check.
"""
import argparse
import collections
import csv
from decimal import Decimal, getcontext
import hashlib
from pathlib import Path
import re
import urllib.request

getcontext().prec = 40
HERE = Path(__file__).resolve().parent
BASE = "https://www.worldofnumbers.com/borderprp({}).txt"
COMMIT = "a68dc29a7667f71e363991addc73060ed9e1f12d"
GAP_URL = f"https://raw.githubusercontent.com/primegap-list-project/prime-gap-list/{COMMIT}/allgaps.sql"
INPUTS = {"allgaps.sql": GAP_URL}
for start in range(0, 35000, 5000):
    limits = f"{start:05d}-{start + 4999:05d}"
    INPUTS[f"border-{limits}.txt"] = BASE.format(limits)
INPUTS["border.txt"] = BASE.format("35000-99999")
REVERT = "d6d3341442fe1193c57adf321731d669bbbbb1b5"
INPUTS["borderrevert.patch"] = f"https://github.com/primegap-list-project/prime-gap-list/commit/{REVERT}.patch"
ROW = re.compile(r"^(\d+)\s+-(\d+)\s+\+?(\d+)\s+\*(\d+)\s+([0-9,.]+)\s*(.*)$")
LN10 = Decimal(10).ln()
NAME = {
    'PDG':'Patrick De Geest', 'MLB':'Milton L. Brown', 'AN':'Anand Nair',
    'PK':'Peter Kaiser', 'RP':'Robert Price', 'SM':'Stefano Morozzi',
    'KEP':'Kenneth Egtved Pedersen', 'LRP':'Lelio R. Paula', 'SB':'Serge Batalov',
    'RC':'Ray Chandler', 'AW':'Alexander Weiss', 'JE':'Jason Earls',
    'DA':'Dirk Augustin', 'ET':'Edward Trice', 'DH':'Daniel Heuer',
}

def sources(fetch):
    for fn, url in INPUTS.items():
        path = HERE / fn
        if not path.exists() and fetch:
            with urllib.request.urlopen(url, timeout=45) as response:
                path.write_bytes(response.read())
        if not path.exists():
            raise FileNotFoundError(f"Missing {fn}. Use --fetch or provide local snapshot.")
    manifest = HERE / "snapshot.sha256"
    digest = ''.join(f"{hashlib.sha256((HERE / fn).read_bytes()).hexdigest()}  {fn}\n" for fn in INPUTS)
    if manifest.exists() and manifest.read_text() != digest:
        raise ValueError("Snapshot mismatch. Border tables are revised periodically. Use the archived files.")
    manifest.write_text(digest)

def read_records():
    # Parse result rows as data without executing SQL.
    prefix = "INSERT INTO gaps VALUES("
    records = {}
    for line in (HERE / "allgaps.sql").read_text().splitlines():
        if not line.startswith(prefix):
            continue
        data, = csv.reader([line[len(prefix):-2]], quotechar="'")
        gap, _, _, _, status, author, year, merit, digits, p = data
        assert int(gap) not in records
        records[int(gap)] = (int(digits), merit, p, author, year, status)
    return records

def prime_list(limit):
    sieve = bytearray([1]) * (limit+1)
    for i in range(2,limit+1):
        if sieve[i]:
            yield i
            for j in range(i*i,limit+1,i):
                sieve[j] = 0

def author(entry):
    code = entry.split('(')[0].strip()
    return NAME.get(code.upper(), code or "Unspecified")

def write(name, rows):
    with (HERE / name).open("w",encoding="utf-8",newline="") as f:
        out = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def main(fetch):
    sources(fetch)
    records = read_records()
    before = (HERE / "borderrevert.patch").read_text()
    removed = {(int(g),p) for g,p in re.findall(
        r"^-INSERT INTO gaps VALUES\((\d+),0,'C','\?','.',[^\n]*?,'([^']+)'\);",before,re.MULTILINE)}
    assert len(removed)==690
    primes = tuple(prime_list(10000))
    complete = 0
    rows = []
    exceptions = []
    for fn,url in list(INPUTS.items())[1:-1]:
        for lineno, line in enumerate((HERE / fn).read_text(encoding='latin1').splitlines(),1):
            if not re.match(r"^[1-9]",line) or '?' in line:
                continue
            match = ROW.match(line)
            if not match:
                raise ValueError((fn, lineno, line))
            complete += 1
            n, lo, hi, given = map(int,match.groups()[:4])
            gap = lo+hi
            if gap != given:
                exceptions.append(dict(n=n, lower=f"10^{n} - {lo}", upper=f"10^{n} + {hi}",
                    printed_gap=given, offset_sum=gap, sum_in_catalog=gap in records,
                    source_notes=match[6], source_url=url, source_line=lineno))
                continue
            old = records.get(gap)
            if old and old[0] < n:
                continue
            if old and old[0] == n:
                # Equal lengths in this snapshot are either the same entry
                # or a smaller listed start. Test explicitly via source offset
                # or use the wider merit margin of the short-number cases.
                old_offset = re.fullmatch(r"10\^\s*(\d+)\s*-\s*(\d+)",old[2])
                if old_offset and int(old_offset[1]) == n:
                    if int(old_offset[2]) >= lo:
                        continue
                elif n < 10 and old[2].isdigit():
                    if int(old[2]) <= 10**n - lo:
                        continue
                elif Decimal(old[1]) - Decimal("0.000051") > Decimal(gap)/(n*LN10) + Decimal("0.0000001"):
                    continue
                else:
                    raise ValueError(("Check equal length manually",n,lo,gap,old))
            # Every selected n is at least 9,202. The neglected log1p
            # correction is below 10^-9190, far below displayed precision.
            assert n>=9202 and lo<10**8
            merit = Decimal(gap)/(n*LN10)
            assert abs(merit - Decimal(match[5].replace(',','.'))) < Decimal('0.00051')
            assert not old or merit > Decimal(old[1])+Decimal('0.00005')
            for p in primes:
                rem = pow(10,n,p)
                if (rem-lo)%p == 0 or (rem+hi)%p == 0:
                    raise ValueError(("Endpoint has divisor",p,n,lo,hi))
            notes = match[6].strip()
            left,right = notes.split('|') if notes else ('','')
            flag = ('tbv' if 'tbv' in notes.lower() else
                    'vb both' if all('vb' in e.lower() for e in [left,right]) else
                    'vb one' if 'vb' in notes.lower() else 'no verification flag')
            digits, value, prior, prior_author, year, status = old or ('',)*6
            rows.append(dict(comparison="higher merit" if old else "size absent",
                gap=gap, n=n, lower=f"10^{n} - {lo}", upper=f"10^{n} + {hi}",
                merit=f"{merit:.12f}", listed_merit=value, listed_lower=prior,
                listed_author=prior_author, listed_year=year, listed_status=status,
                lower_credit=author(left), upper_credit=author(right), source_flag=flag,
                in_reverted_batch="yes" if (gap,f"10^{n} - {lo}") in removed else "no",
                source_notes=notes, source_url=url, source_line=lineno))
    rows.sort(key=lambda x:(x["gap"],x["n"]))
    best = {}
    for row in rows:
        best.setdefault(row["gap"],row)
    main_rows = sorted(best.values(),key=lambda x:(x['comparison'],x['gap']))
    alternatives = [row for row in rows if row != best[row["gap"]]]
    write("border_candidates.csv",main_rows)
    first_pass = [r for r in main_rows if r["in_reverted_batch"]=="no"]
    write("outside_reverted_batch.csv",first_pass)
    print("Outside reverted batch:",dict(collections.Counter(r["comparison"] for r in first_pass)))
    write("alternate_starts.csv",alternatives)
    write("source_discrepancies.csv",exceptions)
    print(f"{len(records):,} listed gaps. {complete:,} complete positive-exponent source rows.")
    print(f"{len(exceptions)} inconsistent offset sums set aside. {len(rows)} candidate intervals.")
    print(f"{len(alternatives)} secondary starts. Best per size:",dict(collections.Counter(r['comparison'] for r in main_rows)))
    print("Source verification flags:",dict(collections.Counter(r['source_flag'] for r in main_rows)))
    print("No prime divisor <=10,000 at either endpoint of the candidate intervals.")

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch",action="store_true",help="download missing inputs")
    main(parser.parse_args().fetch)
