"""Summarize the frozen chain trial and the standalone screen benchmark."""
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
from pathlib import Path
import csv,sys
from math import fsum
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
for name in ('pairs','timing'):
    rows=list(csv.DictReader((base/(name+'.tsv')).open(),delimiter='\t'))
    if name=='pairs':
        assert len(rows)==16
        assert all(rows[j]['lo']==rows[j-1]['hi'] for j in range(1,len(rows)))
        for k in ['links','screens','excess']:print(k,sum(int(r[k]) for r in rows))
        print('Matched width',int(rows[-1]['hi'])-int(rows[0]['lo']))
    else:
        assert len(rows)==16
        print('Matched screen calls per method',sum(int(r['batches']) for r in rows))
    for mode in ['all','1','0']:
        trial=[r for r in rows if mode=='all' or r['ref_first']==mode]
        def time(label):return fsum(float(row[label+'_secs']) for row in trial)
        a,b=time('ref'),time('fast')
        win=sum(float(row['fast_secs'])<float(row['ref_secs']) for row in trial)
        print(name,'reference first',mode,f'reference {a:.6f} s optimized {b:.6f} s',f'gain {100*(a/b-1):+.3f}%',f'faster {win}/{len(trial)}')
