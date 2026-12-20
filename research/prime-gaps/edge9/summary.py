"""Reconcile timed passes and estimate the sensitivity to row and run order."""
from pathlib import Path
from math import isclose
import sys

home=Path(__file__).resolve().parent
def load(path):
    header,*lines=path.read_text().splitlines()
    table={}
    for s in lines:
        row=dict(zip(header.split(),s.split(),strict=True))
        key=(int(row['wheel']),int(row['row']),row['policy'],int(row['pass']))
        assert key not in table
        table[key]=row
    return table

def summarize(data):
    print('wheel policy windows selected marked unique tests skips early cpu_first cpu_second cpu_mean mass rate_per_billion_s gain_pct base_first_pct edge_first_pct omit_min_pct omit_max_pct rows_better')
    assert len(data)==64
    for wheel in [379,401]:
        def get(i,policy,run):
            return data[wheel,i,policy,run]
        ids=list(range(1,9))
        for i in ids:
            for policy in ('base','edge'):
                one,two=(get(i,policy,rep) for rep in (1,2))
                assert all(one[k]==two[k] for k in one if k not in ('pass','order','cpu_s'))
                assert {one['order'],two['order']}=={'1','2'}
                assert float(one['cpu_s'])>0 and float(two['cpu_s'])>0
            base,edge=(get(i,p,1) for p in ('base','edge'))
            assert all(base[k]==edge[k] for k in 'first windows c16 c32 c65 c196 c262'.split())
            assert {base['order'],edge['order']}=={'1','2'}
            assert int(base['selected'])-int(base['unique'])==int(edge['selected'])-int(edge['unique'])
        def timing(rows,policy,first=None):
            return sum(float(get(i,policy,r)['cpu_s']) for i in rows for r in (1,2)
                       if first is None or get(i,first,r)['order']=='1')/(2 if first is None else 1)
        def mass(rows,policy):
            return sum(float(get(i,policy,1)['mass']) for i in rows)
        def gain(rows,first=None):
            ratio=mass(rows,'edge')/mass(rows,'base')
            return 100*(ratio*timing(rows,'base',first)/timing(rows,'edge',first)-1)
        leave=[gain([i for i in ids if i!=j]) for j in ids]
        for policy in ('base','edge'):
            totals=[sum(int(get(i,policy,1)[k]) for i in ids) for k in 'windows selected marked unique tests skips early'.split()]
            t1,t2=(timing(ids,policy,p) for p in (policy,'base' if policy=='edge' else 'edge'))
            t=timing(ids,policy)
            score=mass(ids,policy)
            rel=['-']*6
            if policy=='edge':
                rel=[f'{x:.4f}' for x in (gain(ids),gain(ids,'base'),gain(ids,'edge'),min(leave),max(leave))]
                rel.append(sum(gain([i])>0 for i in ids))
            print(wheel,policy,*totals,f'{t1:.6f}',f'{t2:.6f}',f'{t:.7f}',f'{score:.12g}',f'{score*1.e9/t:.7f}',*rel)

if __name__=='__main__':
    rows=load(Path(sys.argv[1]) if len(sys.argv)>1 else home/'paired.txt')
    if len(sys.argv)>2:
        reference=load(Path(sys.argv[2]))
        assert rows.keys()==reference.keys()
        for key,row in rows.items():
            for k,v in row.items():
                old=reference[key][k]
                if k in ('mass','best'):
                    assert isclose(float(v),float(old),rel_tol=1.e-10)
                elif k!='cpu_s':
                    assert v==old
    summarize(rows)
