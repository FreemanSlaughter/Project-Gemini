"""Apply both policies to the same windows and count completed gaps above thresholds.

This is a calibration run. It reuses a subset of the production windows.
"""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from groups import GROUPS
from scan import HERE, ROOT

sys.path.insert(0,str(ROOT/'filter5'))
from build import generate

BLOCKS=64


def instrument(wheel,output):
    engine = ROOT/'highengine'
    source = generate((engine/'search.cpp').read_text())
    edits = [
        ('int best=0;double bestmerit=0;', '''int best=0;double bestmerit=0;
   long freq[13]={};'''),
        ('if(w.found[1]-w.found[0]>=best || w.found[1]-w.found[0]>=report_length)finish(w);',
         'finish(w);'),
        ('if(merit>bestmerit || merit>24){',
         '''for(int j=0;j<=12;j++)freq[j]+=merit>2*j;
     if(merit>bestmerit || merit>24){'''),
        ('#ifdef MEASURE\n model.show();', '''cout<<"freq";
 for(auto f:freq)cout<<" "<<f;
 cout<<endl;
#ifdef MEASURE
 model.show();''')
    ]
    for a,b in edits:
        if source.count(a)!=1:
            raise ValueError('Search source changed at '+a)
        source=source.replace(a,b)
    flags=[f'-DPRIMORIAL_BOUND={wheel}']
    if wheel>139:
        flags.append('-DPROFILE331')
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',engine,*flags,
                    '-x','c++','-','-lgmpxx','-lgmp','-o',output],check=True,input=source,text=True)


def trial(binary,n,i,first,cut,early):
    cmd=[binary,*map(str,[n,i,first,BLOCKS,cut,early])]
    proc=subprocess.run(cmd,cwd=HERE,text=True,capture_output=True,check=True)
    counts=proc.stderr.splitlines()[-1].split()
    rows=proc.stdout.splitlines()
    final=rows.pop().split()
    if final[0]!='freq' or len(final)!=14:
        raise ValueError('Missing histogram')
    freq=list(map(int,final[1:]))
    selected,tests=int(counts[2]),int(counts[4])
    stopped=int(counts[10]) if early else 0
    if freq[0]!=selected-stopped or freq!=sorted(freq,reverse=True):
        raise ValueError('Inconsistent paired-test histogram')
    if freq[-1]:
        for line in rows:
            if float(line.split()[0])>=24:
                print('Cross-check this candidate',line,file=sys.stderr)
    return selected,tests,freq


def main():
    print('run','start','windows','selected','prefix_pairs','screens',
          *(f'above{2*j}' for j in range(13)),sep='\t',flush=True)
    with TemporaryDirectory() as temp:
        for group,wheel,n,start,blocks,early,cuts in GROUPS:
            if not early:
                continue
            binary=Path(temp)/f'compare{wheel}'
            if not binary.exists():
                instrument(wheel,binary)
            first=start+((blocks-BLOCKS)//2)*16384
            for i,cut in cuts.items():
                full=trial(binary,n,i,first,cut,0)
                filtered=trial(binary,n,i,first,cut,early)
                if full[0]!=filtered[0] or full[1]<filtered[1] or any(
                        a<b for a,b in zip(full[2],filtered[2],strict=True)):
                    raise ValueError('Early stops produced extra hits or screens')
                for k,(sel,tests,freq) in [(0,full),(early,filtered)]:
                    print(group+str(i),first,BLOCKS*16384,sel,k,tests,*freq,sep='\t',flush=True)


if __name__=='__main__':
    main()
