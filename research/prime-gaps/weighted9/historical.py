"""Re-scan three blocks containing earlier certified gaps and match both endpoint integers."""
import argparse,subprocess
from pathlib import Path
from study import HERE,table,output
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=HERE.parent)
p.add_argument('--bin',type=Path,default=HERE/'build')
a=p.parse_args()
output(*'source run m gap merit start policy selected tests skipped matched'.split())
for r in table(HERE,'retention'):
    if (r['run'],r['m']) not in [('h1','5364389'),('h16','8769930'),('k11','13464521')]:continue
    folder=a.root/r['source']
    m=int(r['m'])
    row=int(r['run'][1:])
    first=1+16384*((m-1)//16384)
    hit,=[x for x in table(folder,'results') if x['run']==r['run'] and int(x['multiplier'])==m]
    def run(method):
        cuts=[int(r[k]) for k in ('max16','max32','max65','max196')]
        if method!='original':cuts[2]+=1
        cmd=[(a.bin/method).resolve(),*map(str,[13800,row,first,1,cuts[0],56,'cascade',*cuts[1:]])]
        proc=subprocess.run(cmd,cwd=folder,check=True,capture_output=True,text=True)
        stats=proc.stderr.split()
        return proc.stdout,stats[:8]+stats[9:]
    for policy in ['original','weighted']:
        data,log=run(policy)
        if policy=='weighted':assert (data,log)==run('reference')
        matched=[line for line in map(str.split,data.splitlines()) if line[5]==str(m)]
        assert len(matched)==int(r[policy])
        if matched:
            assert matched[0][1:4]==[hit[k] for k in ('gap','first_prime','second_prime')]
        output(r['source'],r['run'],m,r['gap'],r['merit'],first,policy,log[2],log[4],log[11],len(matched))
