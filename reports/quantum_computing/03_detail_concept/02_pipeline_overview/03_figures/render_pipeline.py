from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
fig,ax=plt.subplots(figsize=(13,6.4));ax.set_xlim(0,13);ax.set_ylim(0,6.4);ax.axis('off')
def box(x,y,w,h,label,color='#e7f0f5'):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.08',facecolor=color,edgecolor='#315a6b',linewidth=1.2));ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=9.5)
def arrow(a,b):ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=13,color='#315a6b',linewidth=1.4))
box(.25,5.35,2,.65,'Samples and features');box(2.8,5.35,2,.65,'Validate and scale');box(5.35,5.35,2,.65,'Optional PCA');box(8.05,5.35,2,.65,'Coordinates')
for a,b in [((2.25,5.675),(2.75,5.675)),((4.8,5.675),(5.3,5.675)),((7.35,5.675),(8,5.675))]:arrow(a,b)
box(7.25,3.9,1.75,.65,'K-Means');box(10.05,3.9,2,.65,'Similarity graph');arrow((8.7,5.35),(8.2,4.6));arrow((9.5,5.35),(10.95,4.6))
box(9.1,2.55,1.7,.65,'Spectral\nclustering');box(11.05,2.55,1.7,.65,'QUBO / Ising\nQAOA + optimizer');arrow((10.5,3.9),(9.95,3.25));arrow((11.55,3.9),(11.9,3.25))
box(5.1,2.55,2.4,.65,'Cluster assignments','#eaf2e4');arrow((7.9,3.9),(6.8,3.25));arrow((9.1,2.875),(7.55,2.875));ax.plot([11.8,11.8,7.55],[2.55,2.15,2.15],color='#315a6b',linewidth=1.4);arrow((7.55,2.15),(7.25,2.55))
box(4.85,.5,2.9,.7,'Evaluation','#eaf2e4');arrow((6.3,2.55),(6.3,1.25))
box(.25,1.75,2.75,.7,'Shared scoring\ncoordinates','#fff0df');box(.25,.35,2.75,.7,'Diagnosis labels\n(external evaluation only)','#fff0df');arrow((3,2.1),(4.85,1.1));arrow((3,.7),(4.8,.75))
box(9,.5,3.4,.7,'Metrics, status and\nresource records','#eaf2e4');arrow((7.75,.85),(8.95,.85))
fig.savefig(Path(__file__).with_name('pipeline.png'),dpi=180,bbox_inches='tight')
