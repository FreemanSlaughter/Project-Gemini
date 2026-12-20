"""Opportunity cost of each set of cutoffs, using equal samples within each row."""
import csv,sys,math
from groups import rows,GROUPS

def main():
    sample={r['run']:r for r in rows('estimates.tsv')}
    stages={r['run']:r for r in rows('stages.tsv')}
    plan={name+str(i):blocks/32 for name,p,n,start,blocks,k,cuts in GROUPS for i in cuts}
    assert plan.keys()==sample.keys()==stages.keys()
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('group sample prior kept gained lost prior_expected kept_expected gain_pct gained_expected lost_expected new_pairs new_above24'.split())
    for group in [t[0] for t in GROUPS]+['all']:
        keys=[key for key in plan if group=='all' or key.startswith(group)]
        def count(column,table=sample):return sum(int(table[k][column]) for k in keys)
        def project(column):return math.fsum(plan[k]*float(sample[k][column]) for k in keys)
        old,new=project('prior_expected'),project('staged_expected')
        write([group,*(count(j) for j in ('windows','prior','staged','gained','lost')),f'{old:.12g}',f'{new:.12g}',
               f'{100*(new/old-1):.5f}',f"{project('gained_expected'):.12g}",f"{project('lost_expected'):.12g}",
               count('gained_vs_prior',stages),count('gained_above24',stages)])
if __name__=='__main__':main()
