"""Compare scanner variants on the same, previously covered intervals."""
import argparse,sys,math,random,csv,subprocess,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
def test(folder,rounds,length,names,offset):
    with TemporaryDirectory() as temp:
        raw=Path(temp)/'data'
        out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
        out('trial start size order method steps tests hits sha256 cpu'.split())
        for i in range(rounds):
            start=147000004000000000000+offset+((47819201+34567890123*i)%380000000000)
            steps=None
            methods=list(names)
            random.Random(i+1854).shuffle(methods)
            for j,name in enumerate(methods):
                cmd=[(folder/name).resolve(),str(start),str(start+length),'1854',raw]
                r=subprocess.run(cmd,text=True,capture_output=True,check=True)
                stats=r.stdout.splitlines()[-1].split()
                assert stats[0]=='DONE'
                digest=hashlib.sha256(raw.read_bytes()).hexdigest()
                values=(r.stdout.split('DONE through')[0],stats[4],stats[8],digest)
                if steps is None:steps=values
                if steps!=values: raise ValueError((i,name,'Different chains'))
                out([i,start,length,j,name,stats[4],stats[6],stats[8],digest,stats[10]])
                sys.stdout.flush()
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('rounds',type=int)
    p.add_argument('length',type=int)
    p.add_argument('names',nargs='+')
    p.add_argument('--offset',type=int,default=0)
    a=p.parse_args()
    test(a.folder,a.rounds,a.length,a.names,a.offset)
