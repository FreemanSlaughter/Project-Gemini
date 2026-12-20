"""Compute paired speed ratios and leave-one-interval-out sensitivity."""
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
from pathlib import Path
from statistics import median
from math import fsum
import csv
import sys

def total(rows,key):
    return fsum(float(r[key]) for r in rows)

def gain(rows):
    return 100*(total(rows,'base')/total(rows,'trial')-1)

def report(label,rows):
    n=len(rows)
    wins=sum(gain([r])>0 for r in rows)
    drop=[gain(rows[:i]+rows[i+1:]) for i in range(n)]
    first=[r for r in rows if r.get('order')=='base,trial' or r.get('base_first')=='1']
    last=[r for r in rows if r not in first]
    print(f"{label}   {n} pairs   {wins} trial wins")
    print(f"  CPU seconds   base {total(rows,'base'):.6f}   trial {total(rows,'trial'):.6f}")
    print(f"  throughput change   {gain(rows):+.2f}%   median pair {median(gain([r]) for r in rows):+.2f}%")
    print(f"  omit one pair   {min(drop):+.2f}% to {max(drop):+.2f}%")
    print(f"  base first   {gain(first):+.2f}%   trial first {gain(last):+.2f}%")
    if 'links' in rows[0]:
        print(f"  {total(rows,'links'):.0f} links   {total(rows,'tests'):.0f} screens   {total(rows,'excess'):.0f} excess")
    else:
        print(f"  {total(rows,'batches'):.0f} batches per method")

if __name__=='__main__':
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    def read(name):
        with (folder/(name+'.tsv')).open() as f:
            return list(csv.DictReader(f,delimiter='\t'))
    pilot=read('pilot')
    long=read('long')
    report('screen',read('timing'))
    report('pilot',pilot)
    report('long',long)
    report('combined',pilot+long)
