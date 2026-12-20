"""Run and independently audit disjoint jobs, preserving chain hashes for replay."""
from pathlib import Path
import argparse,hashlib,subprocess,os,sys,time,csv,concurrent.futures
HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get("GAP_ROOT", HERE.parent))
BASE=147000004000000000000
WIDTH=10**11
THRESHOLD=1854
STRIDE=1024

def jobs(first,last):
    for i in range(first,last+1):
        yield i,BASE+i*WIDTH,BASE+(i+1)*WIDTH

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('binary',type=Path)
    cli.add_argument('native',type=Path)
    cli.add_argument('work',type=Path)
    cli.add_argument('first',type=int)
    cli.add_argument('last',type=int)
    cli.add_argument('--threads',type=int,default=4)
    args=cli.parse_args()
    if not 0<=args.first<=args.last:cli.error('invalid block number')
    args.work.mkdir(exist_ok=True,parents=True)
    def run(job):
        i,low,high=job
        tag=f'{i:04d}'
        raw=args.work/(tag+'.bin')
        log=args.work/(tag+'.txt')
        params=[str(low),str(high),str(THRESHOLD)]
        res=subprocess.run([args.binary.resolve(),*params,raw],capture_output=True,text=True)
        if res.returncode:raise RuntimeError((i,res.stdout,res.stderr))
        log.write_text(res.stdout)
        lines=res.stdout.splitlines()
        first,last,bound=map(int,lines[0].split()[1:])
        info=lines[-1].split()
        assert lines[0].startswith('CHAIN ') and first<=low<high<=last and bound==THRESHOLD
        assert info[:3]==['DONE','through',str(last)] and int(info[8])==len(lines)-2
        if int(info[8]):
            print('EXCESS',i,lines[1:-1],file=sys.stderr,flush=True)
        check=subprocess.check_output([args.native.resolve(),*params,raw,log,'--stride',str(STRIDE)],text=True).split()
        assert check[:6]==params+[str(first),str(last),info[4]] and check[7:9]==[info[8],str(raw.stat().st_size)]
        with raw.open('rb') as f:assert check[9]==hashlib.file_digest(f,'sha256').hexdigest()
        print(time.strftime('%T',time.gmtime()),tag,'steps',info[4],'gaps',info[8],'seconds',info[-1],file=sys.stderr,flush=True)
        return [i,*check,info[6]]
    emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    emit('block low high threshold first last links examined excess bytes sha256 screens'.split())
    sys.stdout.flush()
    with concurrent.futures.ThreadPoolExecutor(args.threads) as pool:
        for values in pool.map(run,jobs(args.first,args.last)):
            emit(values)
            sys.stdout.flush()
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use Python with assertions enabled')
    main()
