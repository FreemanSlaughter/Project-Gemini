"""Regenerate the production limits from the designs and archived tuning fits."""
from pathlib import Path
import csv,sys,os
here=Path(__file__).resolve().parent
root=Path(os.environ.get('GAP_ROOT',here.parent))
def table(file):
    with file.open() as f:return list(csv.DictReader(f,delimiter='\t'))
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
write('group wheel width first blocks row base max16 max32 max65 max196'.split())
delta=tuple(map(int,(root/'compact9/fit.txt').read_text().splitlines()[-1].split()[:4]))
assert delta==(2,3,3,-4)
for r in table(here/'rows.tsv'):
    c=int(r['cutoff'])
    prev=(c+7,*(round(c*x/569) for x in (534,497,450)))
    new=[x+d for x,d in zip(prev,delta,strict=True)]
    write(['a',367,13800,1,2152,r['row'],c,*new])
for r in table(root/'fresh401/rows.tsv'):
    if int(r["row"])==2:continue
    c=int(r['cutoff'])
    new=[int(r[k]) for k in ('limit16','limit32','limit65','limit196')]
    assert new==[c+12,c-34,c-74,c-133]
    write(['b',401,15200,1,2891,r['row'],c,*new])
for r in table(root/'opt409/rows.tsv')[:16]:
    prev=[int(r[k]) for k in ('cut16','cut32','cut65','cut196')]
    new=[x+d for x,d in zip(prev,(4,3,3,-2),strict=True)]
    write(['c',409,15200,114689,1536,r['row'],prev[0]-8,*new])
for r in table(root/'beyond10/rows.tsv'):
    p=int(r['wheel'])
    if p==443:continue
    label=dict(zip((419,421,431,433,439),'defgh',strict=True))[p]
    new=[int(r[k]) for k in ('cut16','cut32','cut65','cut196')]
    assert int(r['next_m'])==262145
    write([label,p,15200,r['next_m'],768,r['row'],new[0]-12,*new])
