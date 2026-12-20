"""Matched tests of a wider third gate at 379# with a conditional final rule."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,subprocess,math
from itertools import permutations
here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent
with (root/'beyond8/rows.tsv').open() as f:
    base={int(r['row']):int(r['cutoff']) for r in csv.DictReader(f,delimiter='\t')}

def compile_at(folder):
    text=(root/'rank8/compile.py').read_text()
    def edit(a,b):
        nonlocal text
        if text.count(a)!=1:raise ValueError(a)
        text=text.replace(a,b)
    edit('if(!base&&!dump&&!cascade&&!slide)return 1;', '''const bool rescue=mode=="rescue";
 if(!base&&!dump&&!cascade&&!slide&&!rescue)return 1;''')
    edit('if(!dump&&b>c65)continue;','if(!dump&&b>c65+(rescue?8:0))continue;')
    edit('if(d>ceiling)continue;', '''if(d>ceiling)continue;
        if(rescue&&b>c65&&ranker.score(i,sieve,xs,mid,deep,tmp.data()).second<2.5)continue;''')
    (folder/'compile.py').write_text(text)
    exe=folder/'staged'
    subprocess.run([sys.executable,folder/'compile.py','--root',root,'--wheel','379','-o',exe],check=True)
    return exe

def main():
    with TemporaryDirectory() as tmp:
        exe=compile_at(Path(tmp))
        table=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
        table.writerow('row first blocks trial slot method passed_third selected added tests skipped prefix_stops modeled_above42 best_merit best_gap best_m seconds'.split())
        def trial(i,m,blocks):
            a=base[i]
            x,y,z,w=a+7,*(round(a*d/569) for d in (534,497,450))
            def call(mode):
                args=[exe,*map(str,[14400,i,m,blocks,x,56,'cascade' if mode=='loose' else mode,
                                    y,z+8 if mode=='loose' else z,w])]
                r=subprocess.run(args,cwd=root/'frontier',check=True,text=True,capture_output=True)
                log=r.stderr.splitlines()[-1].split()
                assert int(log[0])==blocks*16384
                return list(map(str.split,r.stdout.splitlines())),log
            data,log=call('dump')
            assert len(data)==int(log[14])
            order=list(permutations(('cascade','loose','rescue')))[(i-1)%6]
            for rep,arr in enumerate((order,order[::-1]),1):
                for slot,mode in enumerate(arr,1):
                    out,log=call(mode)
                    extra=mode!='cascade'
                    through=[r for r in data if int(r[2])<=y and int(r[3])<=z+8*extra]
                    kept=[r for r in through if int(r[4])<=w and
                          (mode!='rescue' or int(r[3])<=z or float(r[5])>=2.5)]
                    added=[r for r in kept if int(r[3])>z]
                    assert len(through)==int(log[18]) and len(kept)==int(log[2])
                    selected={int(r[0]) for r in kept}
                    assert all(int(r[5]) in selected for r in out)
                    score=math.fsum(float(r[5])*1.e-13 for r in kept)
                    best=max(((float(r[0]),int(r[1]),int(r[5])) for r in out),default=(0,0,0))
                    if blocks==1 and mode=='loose':
                        assert best[1:]==(10842,68621518)
                    table.writerow([i,m,blocks,rep,slot,mode,len(through),len(kept),len(added),
                        log[4],log[12],log[10],f'{score:.12g}',*best,log[8][:-1]])
                    sys.stdout.flush()
        trial(8,1+(68621518-1)//16384*16384,1)
        for i in base:
            trial(i,67108865,16)

if __name__=='__main__':main()
