"""Recreate the report figure from retained attempt data; requires matplotlib."""
import csv
from pathlib import Path
from statistics import mean, pstdev
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
with (HERE / 'attempts.csv').open(newline='') as f:
    rows = list(csv.DictReader(f))
settings = [('synthetic', 'zscore'), ('synthetic', 'range'), ('wdbc', 'zscore'), ('wdbc', 'range')]
labels = ['Synthetic\nZ-score', 'Synthetic\nCentered range', 'WDBC\nZ-score', 'WDBC\nCentered range']
groups = [[r for r in rows if (r['dataset'], r['scaling']) == key and r['status'] == 'completed'] for key in settings]
if any(len(g) != 3 for g in groups):
    raise ValueError('The figure requires the three recorded successful runs per setting.')
classical = [100 * float(g[0]['classical_optimal_variance_ratio']) for g in groups]
quantum = [100 * mean(float(r['quantum_captured_variance_ratio']) for r in g) for g in groups]
gaps = [[100 * float(r['captured_variance_gap']) for r in g] for g in groups]
fig, (ax, bx) = plt.subplots(2, 1, figsize=(10, 7.4), gridspec_kw={'height_ratios': [1.2, 1]}, constrained_layout=True)
x = list(range(4)); width = .34
ax.bar([i-width/2 for i in x], classical, width, label='Classical optimum', color='#31577b')
ax.bar([i+width/2 for i in x], quantum, width, label='Quantum-assisted mean', color='#dd9941')
ax.set_ylim(0, 100); ax.set_ylabel('Captured variance (%)'); ax.set_title('One-component PCA: matched representations'); ax.set_xticks(x, labels); ax.legend(ncol=2, loc='upper right'); ax.grid(axis='y', alpha=.22); ax.set_axisbelow(True)
for i, (c, q) in enumerate(zip(classical, quantum)):
    ax.text(i, max(c,q)+1.2, f'{c:.3f}% / {q:.3f}%', ha='center', fontsize=8)
bx.bar(x, [mean(g) for g in gaps], width=.48, color='#7e9d81', label='Mean shortfall')
for i, g in enumerate(gaps):
    bx.scatter([i-.09, i, i+.09], g, color='#263a40', s=22, zorder=3)
bx.set_ylabel('Shortfall (percentage points)'); bx.set_title('Classical optimum minus measured direction: individual seeds'); bx.set_xticks(x, labels); bx.set_ylim(bottom=0); bx.grid(axis='y', alpha=.22); bx.set_axisbelow(True)
fig.savefig(HERE.parent / '04_figures/pca_comparison.png', dpi=180)
