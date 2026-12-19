"""Regenerate the matched probability and cost samples."""
import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent

def compile_model(exe):
    engine=root/'highengine'
    src=(engine/'search.cpp').read_text()
    start=src.index(' vector<Work> jobs;')
    src=src[:start]+'''
 Tails model(N,A,B,blocks,primes,atof(argv[6]));
 for(int blk=0;blk<blocks;blk++){
   sieve.run();
   for(int i=0;i<batch;i++){
     int c=length-sieve.counts[i];
     if(c<=cut)model.add(i,c,sieve,xs,mid);
   }
 }
 model.show();
}
'''
    src=src.replace('if(argc!=6)','if(argc!=7)')
    src=src.replace('int main(', '#include "tails.hpp"\nint main(')
    args=['g++','-O3','-march=native','-std=c++17','-DPROFILE331','-DPRIMORIAL_BOUND=359',
          '-DREFERENCE_GMP','-I',engine,'-I',here,'-x','c++','-','-lgmpxx','-lgmp','-o',exe]
    subprocess.run(args,text=True,input=src,check=True)

def rows(folder,name):
    with (root/folder/name).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def main():
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/'tails'
        compile_model(exe)
        print('folder run profile selected threshold K mass screens'.replace(' ','\t'),flush=True)
        for folder in ['aim','early359']:
            old={r['run']:r for r in rows(folder,'estimates.tsv')}
            for row in rows(folder,'counts.tsv'):
                if row['primorial_bound']!='359':
                    continue
                name=row['run']
                n,start,end,cut,actual=map(int,[row[x] for x in ('window_length','first_m','last_m','cutoff','prefix_pairs')])
                blocks=(end-start+1)//16384
                for profile in (['tails','mid'] if folder=='early359' else ['tails']):
                    if len(sys.argv)>2 and profile!=sys.argv[2]:
                        continue
                    if profile=='tails':
                        length=8
                        offsets=[((2*j+1)*blocks)//8-4 for j in range(4)]
                    else:
                        length=64
                        offsets=[(blocks-length)//2]
                    stats={}
                    for off in offsets:
                        first=start+off*16384
                        cmd=[exe,*map(str,[n,int(name[1:]),first,length,cut,row["best_merit"]])]
                        out=subprocess.check_output(cmd,cwd=root/folder,text=True)
                        for line in out.splitlines():
                            count,t,k,s,tst=line.split()
                            v=stats.setdefault((t,int(k) if k.isdigit() else k),[0,0.,0.])
                            v[0]+=int(count)
                            v[1]+=float(s)
                            v[2]+=float(tst)
                    if profile=='tails':
                        for t,field in [('24','gt24'),('30.188030432268','gt30'),('42.540184521014','gt42')]:
                            for k,f in [(0,'_full'),(actual,'_kept')]:
                                nsel,mass,tt=stats[t,k]
                                assert nsel==int(old[name]['sample_selected'])
                                assert abs(mass/float(old[name][field+f])-1)<1e-8
                    for (t,k),(count,s,tests) in stats.items():
                        print(folder,name,profile,count,t,k,f'{s:.11g}',f'{tests:.11g}',sep='\t')
                    sys.stdout.flush()

if __name__=='__main__':
    main()
