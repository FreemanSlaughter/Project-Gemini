"""Run contiguous prime-chain checks. The adjacent pieces bracket each shared boundary."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
import hashlib
from pathlib import Path
import subprocess
import time
import sys

HERE=Path(__file__).resolve().parent
BASE=147*10**18
UNIT=10**11
WIDTH=UNIT//4
def jobs():
    for i in range(1,40):
        for j in range(4):
            lo=BASE+i*UNIT+j*WIDTH
            yield f'{i:02d}-{j}',lo,lo+WIDTH,900 if i<20 else 1854

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('binary',type=Path)
    parser.add_argument('destination',type=Path)
    parser.add_argument('--first',type=int,default=1)
    parser.add_argument('--last',type=int,default=39)
    parser.add_argument('--threads',type=int,default=4)
    a=parser.parse_args()
    if not 1<=a.first<=a.last<=39:parser.error('invalid range')
    exe=a.binary.resolve()
    folder=a.destination
    folder.mkdir(parents=True,exist_ok=True)
    def run(item):
        name,lo,hi,k=item
        dest=folder/(name+'.bin')
        observed=folder/(name+'.txt')
        result=subprocess.run([exe,str(lo),str(hi),str(k),dest],capture_output=True,text=True)
        if result.returncode:
            raise RuntimeError((name,result.returncode,result.stdout,result.stderr))
        lines=result.stdout.splitlines()
        assert lines[0].startswith('CHAIN ') and lines[-1].startswith('DONE through ')
        first,last,limit=map(int,lines[0].split()[1:])
        assert first<=lo<hi<=last and limit==k
        row=lines[-1].split()
        assert int(row[2])==last and int(row[8])==len(lines)-2
        observed.write_text(result.stdout)
        digest=hashlib.sha256(dest.read_bytes()).hexdigest()
        return [name,lo,hi,k,first,last,row[4],row[6],row[8],dest.stat().st_size,digest]
    emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    emit('id low high threshold first last links screens excess bytes sha256'.split())
    with ThreadPoolExecutor(max_workers=a.threads) as pool:
        for out in pool.map(run,(job for job in jobs() if a.first<=int(job[0][:2])<=a.last)):
            emit(out)
            sys.stdout.flush()
            print(time.strftime('%T',time.gmtime()),out[0],out[8],flush=True,file=sys.stderr)
if __name__=='__main__':main()
