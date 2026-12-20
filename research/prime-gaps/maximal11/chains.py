"""Replay each chain with GMP and its producing log. Use 512 for the published sample."""
from search import jobs
from pathlib import Path
import subprocess,time,sys,argparse
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('native',type=Path)
p.add_argument('directory',type=Path)
p.add_argument('--stride',type=int,default=1)
p.add_argument('--wait',action='store_true',help='wait for corresponding production logs')
p.add_argument('--first',type=int,default=1)
p.add_argument('--last',type=int,default=39)
a=p.parse_args()
print('id low high threshold first last links examined excess bytes sha256'.replace(' ','\t'),flush=True)
for tag,lo,hi,threshold in jobs():
    if not a.first<=int(tag[:2])<=a.last:continue
    binary=a.directory/(tag+'.bin')
    log=a.directory/(tag+'.txt')
    if a.wait:
        for i in range(120):
            if log.exists() and '\nDONE through ' in log.read_text():break
            time.sleep(3)
    cmd=[a.native.resolve(),str(lo),str(hi),str(threshold),binary,log,'--stride',str(a.stride)]
    info=subprocess.check_output(cmd,text=True)
    assert len(info.splitlines())==1 and len(info.split())==10
    print(tag,info.strip(),sep='\t',flush=True)
