"""Regenerate Figure X from the retained full-feature PCA metrics."""
from pathlib import Path
import csv
from statistics import mean
import matplotlib.pyplot as plt

here=Path(__file__).resolve().parent
with (here/'full_feature_metrics.csv').open(newline='') as f:
    rows=list(csv.DictReader(f))
groups=[[r for r in rows if int(r['k'])==k and r['status']=='completed'] for k in (2,4)]
if any(len(g)!=3 for g in groups):
    raise ValueError('Expected three successful attempts per dimension')
classical=[100*float(g[0]['classical_captured_variance']) for g in groups]
measured=[100*mean(float(r['quantum_captured_variance']) for r in g) for g in groups]
gaps=[[100*(float(r['classical_captured_variance'])-float(r['quantum_captured_variance'])) for r in g] for g in groups]
seeds=[[int(r['seed']) for r in g] for g in groups]
if any(seed_group != [7, 42, 101] for seed_group in seeds):
    raise ValueError(f'Expected seeds 7, 42, and 101 in order; got {seeds}')
fig,(a,b)=plt.subplots(2,1,figsize=(8.3,7),gridspec_kw={'height_ratios':[1.15,1]},constrained_layout=True)
x=[0,1];w=.3
a.bar([i-w/2 for i in x],classical,w,color='#31577b',label='Classical PCA')
a.bar([i+w/2 for i in x],measured,w,color='#dd9941',label='Quantum-assisted mean')
a.set_ylim(0,100);a.set_ylabel('Captured variance (%)');a.set_title('Full-feature WDBC representation');a.set_xticks(x,['2 directions','4 directions']);a.legend(loc='upper left');a.grid(axis='y',alpha=.2);a.set_axisbelow(True)
for i,(c,q) in enumerate(zip(classical,measured)):a.text(i,max(c,q)+1.2,f'{c:.3f}% / {q:.3f}%',ha='center',fontsize=10)
b.bar(x,[mean(g) for g in gaps],.43,color='#7e9d81')
seed_styles={7:('#1f4e79','o'),42:('#b45f06','s'),101:('#674ea7','^')}
seed_offsets={7:-.08,42:0,101:.08}
for i,g in enumerate(gaps):
    for seed,gap in zip(seeds[i],g):
        color,marker=seed_styles[seed]
        b.scatter(i+seed_offsets[seed],gap,color=color,marker=marker,s=34,zorder=3,label=f'Seed {seed}' if i==0 else None)
b.legend(title='Run seed',loc='upper left',ncols=3,fontsize=9,title_fontsize=9)
b.set_xticks(x,['2 directions','4 directions']);b.set_ylim(bottom=0);b.set_ylabel('Shortfall (percentage points)');b.set_title('Classical minus quantum-assisted captured variance');b.grid(axis='y',alpha=.2);b.set_axisbelow(True)
fig.savefig(here.parent/'04_figures/full_feature_pca.png',dpi=180)
