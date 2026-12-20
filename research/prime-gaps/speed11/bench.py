"""Benchmark matched intervals and have the independent native verifier sample each chain."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv,subprocess,sys

def run(scanner,verifier,folder):
    writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    writer.writerow('low high threshold first last links examined excess bytes sha256 tests scan_seconds'.split())
    start=147*10**18
    for threshold in (900,1050,1854):
        params=[str(start),str(start+10**9),str(threshold)]
        log=folder/'out.txt'
        data=folder/'out.bin'
        with log.open('w') as f:subprocess.run([scanner,*params,data],stdout=f,check=True)
        checked=subprocess.check_output([verifier,*params,data,log,'--stride','4096'],text=True)
        stats=log.read_text().splitlines()[-1].split()
        writer.writerow(checked.split()+[stats[6],stats[10]])
        sys.stdout.flush()

if __name__=='__main__':
    with TemporaryDirectory() as t:run(*[Path(x).resolve() for x in sys.argv[1:]],Path(t))
