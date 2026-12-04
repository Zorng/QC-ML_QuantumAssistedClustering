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
fig,(a,b)=plt.subplots(2,1,figsize=(8.3,7),gridspec_kw={'height_ratios':[1.15,1]},constrained_layout=True)
x=[0,1];w=.3
a.bar([i-w/2 for i in x],classical,w,color='#31577b',label='Classical PCA')
a.bar([i+w/2 for i in x],measured,w,color='#dd9941',label='Quantum-assisted mean')
a.set_ylim(0,100);a.set_ylabel('Captured variance (%)');a.set_title('Full-feature WDBC representation');a.set_xticks(x,['2 directions','4 directions']);a.legend(loc='upper left');a.grid(axis='y',alpha=.2);a.set_axisbelow(True)
for i,(c,q) in enumerate(zip(classical,measured)):a.text(i,max(c,q)+1.2,f'{c:.3f}% / {q:.3f}%',ha='center',fontsize=10)
b.bar(x,[mean(g) for g in gaps],.43,color='#7e9d81')
for i,g in enumerate(gaps):b.scatter([i-.08,i,i+.08],g,c='#263a40',s=28,zorder=3)
b.set_xticks(x,['2 directions','4 directions']);b.set_ylim(bottom=0);b.set_ylabel('Shortfall (percentage points)');b.set_title('Classical minus quantum-assisted captured variance');b.grid(axis='y',alpha=.2);b.set_axisbelow(True)
fig.savefig(here.parent/'04_figures/full_feature_pca.png',dpi=180)
