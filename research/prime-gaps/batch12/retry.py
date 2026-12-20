"""Force speculative retry by steering the first step to a base-2 pseudoprime."""
from pathlib import Path
import csv,hashlib,sys,subprocess
from tempfile import TemporaryDirectory

exe1,exe2=[Path(s).resolve() for s in sys.argv[1:3]]
root=Path(sys.argv[3]) if len(sys.argv)>3 else Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'speed11'))
from replay import check,prime
emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
emit('first liar bound width links gaps baseline_tests paired_tests sha256'.split())
with TemporaryDirectory() as temp:
    tmp=Path(temp)
    for first,liar in [(341550071728289,341550071728321),(3825123056546412979,3825123056546413051),(2152302898729,2152302898747)]:
        assert prime(first) and not prime(liar) and pow(2,liar-1,liar)==1
        k=liar-first
        stop=first+100_000
        data=[]
        for exe in [exe1,exe2]:
            path=tmp/'steps'
            log=tmp/'log'
            args=[exe,str(first),str(stop),str(k),path]
            text=subprocess.check_output(args,text=True)
            log.write_text(text)
            lo,high,hits,count,examined=check(first,stop,k,path,log)
            assert count==examined and hits[0][1]==first
            tests=int(text.splitlines()[-1].split()[6])
            data.append((tests,path.read_bytes(),text.splitlines()[:-1]))
        assert data[0][1:]==data[1][1:] and data[1][0]>data[0][0]
        emit([first,liar,k,stop-first,count,len(hits),data[0][0],data[1][0],hashlib.sha256(data[0][1]).hexdigest()])
