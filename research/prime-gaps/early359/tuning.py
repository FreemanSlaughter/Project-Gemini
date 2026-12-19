"""Compare 359# multiplier bands, survivor cutoffs and early stopping depths."""
from collections import defaultdict
import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from scan import HERE, build

FIRSTS = (10**6, 10**8, 10**9, 3*10**9, 6*10**9, 12*10**9)
BLOCKS = 8
WIDTHS = [(15200,635,32,0.55), (13600,560,34,0.49)]
ROWS = (1, 2, 3, 4)
DEPTHS = (0, 24, 32, 34, 40, 48, 56, 64)


def score(binary, width, cutoff, first):
    data = defaultdict(lambda:[0,0.,0.,0.,0.])
    for row in ROWS:
        args = [width,row,first,BLOCKS,cutoff+6,0]
        r = subprocess.run([binary,*map(str,args)],cwd=HERE,text=True,capture_output=True,check=True)
        for fields in csv.DictReader(r.stdout.splitlines(),delimiter=' '):
            c,k = int(fields['cut']),int(fields['prefix'])
            if c<cutoff-6 or k not in DEPTHS:
                continue
            values = data[c,k]
            values[0]+=int(fields['selected'])
            for i,key in enumerate(['tests_model','score24','score30','score42'],1):
                values[i]+=float(fields[key])
    return data


def study(binary):
    print('length first_m sample_windows settings cutoff K selected modeled_screens '
          'modeled_gt24 modeled_gt30 modeled_gt42 seconds_model modeled_gt42_per_second'.replace(' ','\t'))
    for n,cut,k,sieve_us in WIDTHS:
        for first in FIRSTS:
            search = score(binary,n,cut,first)
            windows = BLOCKS*len(ROWS)*16384
            for key,stats in search.items():
                seconds = (sieve_us*windows+8.2*stats[1])/1e6
                stats.extend((seconds,stats[4]/seconds))
            same = [key for key in search if key[0]==cut]
            emit = [('full',(cut,0)),('baseline',(cut,k)),('longer',(cut,48)),
                    ('best_K',max(same,key=lambda t:search[t][-1])),
                    ('best_grid',max(search,key=lambda t:search[t][-1]))]
            for label,key in emit:
                print(n,first,windows,label,*key,*(f'{x:.10g}' for x in search[key]),sep='\t',flush=True)


def main():
    with TemporaryDirectory() as tmp:
        if len(sys.argv)>1:
            model=Path(sys.argv[1]).resolve()
        else:
            model=Path(tmp)/'model'
            build(359,True,model,model=True)
        study(model)


if __name__=='__main__':
    main()
