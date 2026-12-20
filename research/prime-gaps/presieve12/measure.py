"""Paired timing on identical scans inside the 147000004000000000000 continuation."""
from pathlib import Path
import csv
from hashlib import sha256
from tempfile import TemporaryDirectory
import subprocess,sys

def main():
    executables={name:Path(exe).resolve() for name,exe in zip(('baseline','lazy'),sys.argv[1:],strict=True)}
    emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    emit('row pass first low high threshold first_anchor last_anchor links tests excess bytes sha256 baseline_cpu lazy_cpu'.split())
    with TemporaryDirectory() as tmp:
        file=Path(tmp)/'chain.bin'
        for i in range(16):
            lo=147000004000000000000+(i+1)*25*10**9+4612320
            hi=lo+500000000
            expected=None
            for rep in range(2):
                sequence=('baseline','lazy') if (rep+i)%2==0 else ('lazy','baseline')
                times={}
                for kind in sequence:
                    out=subprocess.run([executables[kind],str(lo),str(hi),'1854',file],text=True,capture_output=True,check=True)
                    log=out.stdout.splitlines()
                    lines=log[-1].split()
                    snapshot=log[:-1],lines[:-1],file.read_bytes()
                    if expected is None:expected=snapshot
                    if snapshot!=expected:raise ValueError('scanner mismatch')
                    times[kind]=lines[-1]
                header=log[0].split()
                emit([i+1,rep+1,sequence[0],lo,hi,1854,header[1],header[2],lines[4],lines[6],lines[8],
                     len(snapshot[-1]),sha256(snapshot[-1]).hexdigest(),times['baseline'],times['lazy']])
                sys.stdout.flush()
if __name__=='__main__':main()
