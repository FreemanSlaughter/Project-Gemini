"""Compare the two pools and a sweep of alternate widths at fixed centers."""
from pathlib import Path
import statistics

def show(name,path):
    data=[line.split() for line in Path(path).read_text().splitlines()[1:]]
    width=int(data[0][1])
    assert all(int(row[1])==width for row in data)
    rates=sorted((float(row[-1]) for row in data),reverse=True)
    average=statistics.mean(rates[:20])
    print(name,width,len(rates),f'{rates[0]:.9e}',f'{average:.9e}',sep='\t')

print('source','width','count','best_rate','mean_top20_rate',sep='\t')
show('210','build/scores.txt')
show('210r','build/ascore.txt')
for w in range(13600,17201,400):
    show('210_subset',f'build/tmp.{w}')
