"""Time the same intervals with and without a second vector in flight."""
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
from pathlib import Path
import sys,hashlib,csv,subprocess

def run(scanner,folder,lo,width):
    chain=folder/'trial.bin'
    lines=subprocess.check_output([scanner,str(lo),str(lo+width),'1854',chain],text=True).splitlines()
    tail=lines[-1].split()
    assert tail[0]=='DONE' and tail[9]=='CPU'
    return (lines[:-1],tail[:-2]),chain.read_bytes(),tail[-1]

def main(root,args):
    long='--long' in args
    if long:args.remove('--long')
    width=2_500_000_000 if long else 500_000_000
    names=['base',*args]
    output=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    output(['lo','order','links','tests','excess','sha256',*names])
    for i in range(4 if long else 12):
        low=147000004000000000000+70_000_000_000*i
        if long:low+=1_000_000_000_000
        order=names[i%len(names):]+names[:i%len(names)]
        if i%4>=2:order.reverse()
        results={name:run(root/name,root,low,width) for name in order}
        (lines,fields),raw,_=results['base']
        assert all(results[name][:2]==results['base'][:2] for name in names)
        output([low,','.join(order),*fields[4:9:2],hashlib.sha256(raw).hexdigest(),*[results[n][-1] for n in names]])
        sys.stdout.flush()
if __name__=='__main__':main(Path(sys.argv[1]).resolve(),sys.argv[2:])
